from ngnix:alpine
copy index.html /usr/share/ngnix/html
copy ngnix.conf /etc/ngnix/ngnix.conf
expose 80