FROM golang:1.23-alpine AS build
WORKDIR /build
COPY go.mod .
COPY go.sum .
RUN go mod download
COPY . .
# Ensure module metadata is up to date (required by dependencies)
RUN go mod tidy
# Build exporter binary
RUN go build -o exporter ./cmd/exporter

FROM alpine:3.19
WORKDIR /app
COPY --from=build /build/exporter /app/exporter
COPY config.example.yaml /app/config.yaml
EXPOSE 9100
ENTRYPOINT ["/app/exporter"]
CMD ["-config", "config.yaml", "-listen", ":9100"]
