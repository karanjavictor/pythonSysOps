This is a repository that includes materials for the Python System Operations course
The errors.py file includes examples of reading a log file sample_log.txt and logging the errors in the terminal
The files.py file includes examples of reading, writing, appending to a file and logging the files in the terminal
The project also includes a kubernetes demo with minikube and a mongoDB deployment
The docker images are nanajanashia/k8s-demo-app:v1.0 for the web application and mongo:5.0 for the mongoDB deployment
The mongo.yaml file includes the deployment and service for the mongoDB deployment
The mongo-secret.yaml file includes the secret for the mongoDB deployment
The mongo-config.yaml file includes the configmap for the mongoDB deployment
To run the project ensure you have minikube installed and running and then run the following commands:
minikube start
kubectl apply -f mongo-secret.yaml
kubectl apply -f mongo-config.yaml
kubectl apply -f mongo.yaml
get your minikube ip with the following command:
minikube ip

access your web browser and navigate to http://<minikube ip>:NodePort in this case the NodePort is 30100 and is located in the webapp.yaml file you can find it in the ports section you can edit the nodeport to any available port between 30000 and 32767
