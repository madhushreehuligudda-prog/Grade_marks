FROM python:3.12-slim
WORKDIR /marks
COPY . .
CMD ("python","marks.py")