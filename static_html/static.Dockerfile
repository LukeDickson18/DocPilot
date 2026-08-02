# Declare the image to use
# FROM image_name:tag
FROM python:latest
# docker build -t pyapp . , -t is for tag, . is for current directory and pyapp is the name of the image
# docker run -it pyapp, -it is for interactive mode, -d is for detached mode

WORKDIR /app

RUN mkdir -p /static_folder
COPY ./src .

# RUN echo "Hello World" > index.html


# Running python server
# python -m http.server 8000 we use CMD in Docker with " ", for each argument
CMD ["python", "-m", "http.server", "8000"]
# docker run -it -p 8000:8000 pyapp

