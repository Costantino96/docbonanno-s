FROM python:3.12-slim

ENV LANG=C.UTF-8 LC_ALL=C.UTF-8 PYTHONBUFFERED=1 PYTHONDONTWRITEBYTECODE=1

CMD ["tail", "-f", "/dev/null"]

EXPOSE 3001

COPY requirements.txt /tmp/docbonanno-cfg/requirements.txt

# installing core packages from apt-get
RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        pkg-config \
        net-tools \
        iproute2 \
        iputils-ping \
        cmake \
        build-essential \
        libjpeg-dev \
        libffi-dev \
        libncurses5-dev \
        libtidy-dev \
        libxslt1-dev \
        zlib1g-dev \
        libproj-dev \
        libxml2-dev \
        default-libmysqlclient-dev \
        libpq-dev \
        libmemcached-dev \
    # install pip tools
    && pip install -U pip-tools --no-cache \
    # install COTS (backend site packages) via pip
    && pip-sync /tmp/docbonanno-cfg/requirements.txt \
    # install uwsgi
    && pip install uwsgi --no-cache \
    && pip install pydebug --no-cache \
    && pip install psycopg2-binary --no-cache \
    # FINALLY...do a cleanup
    && apt-get clean && rm -rf /var/lib/apt/lists/* /tmp/* /var/tmp/*

WORKDIR /home/docbonanno

