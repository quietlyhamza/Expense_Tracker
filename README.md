Expense Tracker is a REST API for recording and analyzing personal expenses, built to practice a full backend to cloud deployment workflow. Users can create, read, update, and delete expense records, each linked to a category, and pull basic spending reports grouped by category or by month.

The project covers the full path from local development to a live cloud deployment: a Flask backend with a MySQL database, containerized with Docker, and deployed on AWS using EC2 for compute and RDS for the managed database. The image is built and stored in Amazon ECR before being pulled and run on the EC2 instance.

Key features:

Full CRUD operations for expenses
Category based expense organization with foreign key relationships
Two analytics endpoints: total spend by category and monthly spend trend
Containerized with Docker for consistent local and cloud environments
Deployed on AWS EC2 with a managed MySQL database on AWS RDS

This project was built as a hands on exercise in connecting a Flask application to a cloud hosted database, containerizing it properly, and getting it running reliably on live infrastructure rather than just locally.
