# base image
FROM python:3.9

# workdir
WORKDIR /main


# copy
COPY . /main


# run
RUN pip install -r requirements.txt


# port
EXPOSE 8080


# command
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8080"]
