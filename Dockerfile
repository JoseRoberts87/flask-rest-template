FROM python:3.10.1
ENV PYTHONUNBUFFERED True

RUN apt-get update


ENV APP_HOME /app
WORKDIR $APP_HOME
# copy files
COPY /src  $APP_HOME
COPY pyproject.toml .



# add potry
RUN pip install poetry
RUN poetry config virtualenvs.create false
RUN poetry install --no-interaction --no-ansi

# run gunicorn server
CMD gunicorn --bind :5005 --workers 1 --threads 8 --timeout 0 'main:create_app()'
