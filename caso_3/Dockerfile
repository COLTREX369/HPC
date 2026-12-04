FROM ubuntu:24.04
ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y \
    build-essential openmpi-bin libopenmpi-dev \
    openssh-server python3 python3-pandas python3-matplotlib \
    && mkdir -p /var/run/sshd \
    && ssh-keygen -t rsa -N "" -f /root/.ssh/id_rsa \
    && cp /root/.ssh/id_rsa.pub /root/.ssh/authorized_keys \
    && chmod 600 /root/.ssh/authorized_keys \
    && printf "StrictHostKeyChecking no\nUserKnownHostsFile=/dev/null\n" >> /etc/ssh/ssh_config
WORKDIR /root/caso_3
CMD ["/usr/sbin/sshd", "-D"]