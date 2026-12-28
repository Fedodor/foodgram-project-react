FROM node:24-alpine AS build
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci
COPY . ./
RUN npm run build

FROM alpine:3.23
WORKDIR /app
COPY --from=build /app/build ./build
CMD ["cp", "-r", "build", "result_build"]
