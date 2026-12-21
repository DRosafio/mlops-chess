import mlflow

mlflow.set_tracking_uri("http://localhost:5000")
mlflow.set_experiment("smoke-test")
with mlflow.start_run():
    mlflow.log_metric("score", 1.0)
    mlflow.log_text("it works", "note.txt")
