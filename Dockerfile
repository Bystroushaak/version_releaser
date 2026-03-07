FROM ubuntu:plucky

RUN apt-get update \
 && apt-get install -y debhelper dh-python python3-all python3-setuptools pybuild-plugin-pyproject python3-pip devscripts \
 && apt-get clean \
 && pip install hatchling --break-system-packages

COPY build_in_docker.sh /
