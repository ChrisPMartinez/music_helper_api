# The Music Helper API
Lets you get notes, scales, etc.

## The Dockerfile
That's there in case you wanna deploy this to AWS Lambda. Otherwise, if your're just running it locally, you can safely ignore that file. If you are deploying this to Lambda, [here's a decent article to work from](https://blog.searce.com/fastapi-container-app-deployment-using-aws-lambda-and-api-gateway-6721904531d0)

## Running it locally

### The Virtual Environment 
Like any good Python app, it's generally recommended to use a Virtual Envrionment. 
In your favorite termnal, `cd` to wherever you cloned the repo then type `python -m venv .venv` to create the virtual envrionment. You only need to do this once. Then  you just have to activate it by running either `.venv/Scripts/activate` if you're on a Windows machine or `source .venv/bin/activate` if you're on a Mac or Linux machine. Finally, run `pip install -r requrements.txt` to install all the necessary libraries. You should only have to do this once as well.

### Actually running the thing
Once your virtual environment is up and running you can just type  `python main.py` and it'll fire up the backend.

### The API Documentation
One really cool thing about FastAPI is that it generates its own API documentation. Once it's running, you can go to localhost:8012/docs and it'll show you all the endpoints and what they do. That said, if you're not modifying the code and just running the frontend as/is, you probably don't need it.