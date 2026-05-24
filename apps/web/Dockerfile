FROM node:20-alpine
WORKDIR /app
COPY apps/web/package.json ./
RUN npm i
COPY apps/web .
RUN npm run build
CMD ["npm","run","start"]
