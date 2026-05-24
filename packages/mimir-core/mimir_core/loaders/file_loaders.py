from pathlib import Path
import pandas as pd
from pypdf import PdfReader


def load_pdf(path: str):
    reader = PdfReader(path)
    out = []
    for i, page in enumerate(reader.pages, start=1):
        out.append({"text": page.extract_text() or "", "page": i, "source_type": "pdf"})
    return out


def load_excel(path: str):
    xls = pd.read_excel(path, sheet_name=None)
    out = []
    for sheet, df in xls.items():
        for idx, row in df.iterrows():
            vals = [f"{c}: {row[c]}" for c in df.columns]
            out.append({"text": "; ".join(vals), "sheet": sheet, "row": int(idx) + 2, "source_type": "excel"})
    return out


def load_csv(path: str):
    df = pd.read_csv(path)
    out = []
    for idx, row in df.iterrows():
        out.append({"text": "; ".join([f"{c}: {row[c]}" for c in df.columns]), "row": int(idx) + 2, "source_type": "csv"})
    return out


def load_markdown_or_txt(path: str):
    p = Path(path)
    return [{"text": p.read_text(encoding='utf-8'), "source_type": p.suffix.lower().lstrip('.'), "filename": p.name}]
