FROM python:latest

# Create a python virtual environment
# Isolate our python app and installs from system-level python
RUN python -m venv /opt/venv
ENV PATH=/opt/venv/bin:$PATH


WORKDIR /app

#COPY local_folder/file container_destination
COPY requirements.txt /tmp/requirements.txt
RUN pip install -r /tmp/requirements.txt

COPY ./src .

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]


