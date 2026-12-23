FROM apache/airflow:slim-2.10.5-python3.12

COPY requirements.txt /tmp/shopflow-requirements.txt

RUN mkdir -p /opt/airflow/state /opt/airflow/shopflow \
    && python -m venv /opt/airflow/shopflow-venv \
    && /opt/airflow/shopflow-venv/bin/pip install --no-cache-dir \
       -r /tmp/shopflow-requirements.txt