FROM node:22-alpine AS development

WORKDIR /app

COPY package.json ./

RUN npm install --no-package-lock

EXPOSE 8080

CMD ["npm", "run", "dev"]

FROM development AS builder

COPY . .

RUN npm run build

FROM nginx:alpine AS production

COPY nginx.conf /etc/nginx/conf.d/default.conf

COPY --from=builder /app/dist /usr/share/nginx/html

EXPOSE 80