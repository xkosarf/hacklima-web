FROM python:3.13-alpine AS build
WORKDIR /src
COPY . .
RUN python3 build.py

FROM nginxinc/nginx-unprivileged:1.30.6-alpine-slim
COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY --from=build /src/dist /usr/share/nginx/html
EXPOSE 8080
