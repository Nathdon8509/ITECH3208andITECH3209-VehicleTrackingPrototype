FROM python:3.9

# install app dependencies
RUN apt-get update && apt-get install -y python3 python3-pip
RUN pip install flask==3.0.*
RUN pip install requests

# install app
COPY main.py /
COPY lightbulb.py /

# final configuration
WORKDIR /
EXPOSE 8080
CMD ["python3", "main.py"]