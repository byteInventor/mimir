import os
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select
from app.db.database import Base, engine, get_db
from app.models.models import LLMConfig, KnowledgeBase, User
from app.schemas.schemas import LLMConfigCreate, KnowledgeBaseCreate, ChatRequest

router = APIRouter()
Base.metadata.create_all(bind=engine)

# MVP pseudo-auth

def current_user(db: Session = Depends(get_db)):
    user = db.scalar(select(User).where(User.email == "demo@mimir.local"))
    if not user:
        user = User(email="demo@mimir.local", password_hash="demo")
        db.add(user)
        db.commit()
        db.refresh(user)
    return user

@router.get('/health')
def health():
    return {'ok': True}

@router.get('/llm-configs')
def list_llm_configs(db: Session = Depends(get_db), user: User = Depends(current_user)):
    rows = db.scalars(select(LLMConfig).where(LLMConfig.user_id == user.id)).all()
    return [{"id":r.id,"name":r.name,"provider_type":r.provider_type.value,"default_chat_model":r.default_chat_model,"default_embedding_model":r.default_embedding_model,"is_default":r.is_default} for r in rows]

@router.post('/llm-configs')
def create_llm_config(payload: LLMConfigCreate, db: Session = Depends(get_db), user: User = Depends(current_user)):
    rec = LLMConfig(user_id=user.id, **payload.model_dump())
    if rec.is_default:
        db.query(LLMConfig).filter(LLMConfig.user_id == user.id).update({"is_default": False})
    db.add(rec); db.commit(); db.refresh(rec)
    return {"id": rec.id}

@router.post('/llm-configs/{config_id}/set-default')
def set_default(config_id: str, db: Session = Depends(get_db), user: User = Depends(current_user)):
    rec = db.get(LLMConfig, config_id)
    if not rec or rec.user_id != user.id:
        raise HTTPException(404, 'config not found')
    db.query(LLMConfig).filter(LLMConfig.user_id == user.id).update({"is_default": False})
    rec.is_default = True
    db.commit()
    return {"ok": True}

@router.post('/knowledge-bases')
def create_kb(payload: KnowledgeBaseCreate, db: Session = Depends(get_db), user: User = Depends(current_user)):
    kb = KnowledgeBase(user_id=user.id, **payload.model_dump())
    db.add(kb); db.commit(); db.refresh(kb)
    return {"id": kb.id, "name": kb.name}

@router.get('/knowledge-bases')
def list_kbs(db: Session = Depends(get_db), user: User = Depends(current_user)):
    rows = db.scalars(select(KnowledgeBase).where(KnowledgeBase.user_id == user.id)).all()
    return [{"id":k.id,"name":k.name,"embedding_dimension":k.embedding_dimension} for k in rows]

@router.post('/knowledge-bases/{kb_id}/chat')
def chat_kb(kb_id: str, body: ChatRequest, db: Session = Depends(get_db), user: User = Depends(current_user)):
    kb = db.get(KnowledgeBase, kb_id)
    if not kb or kb.user_id != user.id:
        raise HTTPException(404, 'knowledge base not found')
    chosen_model = body.model
    if not chosen_model:
        cfg = db.scalar(select(LLMConfig).where(LLMConfig.user_id == user.id, LLMConfig.id == body.llm_config_id)) if body.llm_config_id else None
        if not cfg:
            cfg = db.scalar(select(LLMConfig).where(LLMConfig.user_id == user.id, LLMConfig.is_default.is_(True)))
        chosen_model = (cfg.default_chat_model if cfg else None) or os.getenv('DEFAULT_CHAT_MODEL', 'llama3.1')
    return {"answer": "MVP scaffold response", "model_used": chosen_model, "sources": []}
