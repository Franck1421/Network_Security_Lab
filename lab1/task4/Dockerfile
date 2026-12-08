FROM caddy:latest

RUN apk add python3 py3-pip

RUN pip install flask --break-system-packages

COPY . /tmp/configs

EXPOSE 4433/tcp
EXPOSE 4433/udp

CMD ["sh", "-c", "python /tmp/configs/server.py & caddy run --config /tmp/configs/Caddyfile"] 
