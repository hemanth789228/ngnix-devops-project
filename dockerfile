FROM nginx:latest
COPY index.html /usr/share/ngnix/html/index.html
COPY ngnix.conf /etc/ngnix/ngnix.conf
EXPOSE 80