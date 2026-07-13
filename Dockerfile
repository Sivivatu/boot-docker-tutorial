# This is a comment

# Use a lightweight debian os
# as the base image
FROM debian:stable-slim

ENV PORT=8991

# COPY source destination
COPY boot-docker-tutorial /bin/goserver

CMD ["/bin/goserver"]