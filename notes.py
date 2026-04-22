# Web development libraries in python
# Web2py, Django, Flask, Pyramid etc
# Most common; Django, Flask
# Not every library is part of the python installer
# Django follows step-by-step instructions

# Step1 - Install Django using PIP (One time step) PIP-Package Installer for Python
# The command for installation of django using PIP
# is python -m pip install django (Same command is required for installation of any other)
# or pip install django (May not work on every computer ie requires well configured computers)
# Step2 - Locate where the workspace/container folder for django projects 
# Step3 - Create a Django project
# python -m django startproject HammerProject
# A Folder is created and another one with the same name within the project folder called the configuration folder
# Another file called manage.py is created within the folder
# Step4 - Run a server to check whether our project is well configured (This command is repeated several times)
# Command is python manage.py runserver (Command is skippable)

# Database is where we keep our text based data
# Anything input by a user and submitted is collected by a backend language(python, php) and it is forwarded to a database
# All data is then kept in a database table (Row by column format)
# Rows have general user input
# Columns have particular input

# Every Django project comes with starting tables / functionalities eg sessions, login, register(user registration
# Step5 - Migrate the table (custom tables) that come with django projects
# python manage.py migrate
# Login to the user panel by going to localhost:8000/admin

# Install Django using PIP
# Locate the workspace/container folder for django projects
# Create a django project
# Run migrate to create database tables
# Create a superuser
# Run the server and login to the admin panel(localhost:8000/admin)
# Login to the user panel by going to localhost:8000/admin

# How to create our own interfaces
# Django says if you have an application
# 1.User Reg
# 2.User login 
# 2.User logout
# 2.User profile

#1. Creating django applications
# we write a command python manage.py startup account(the name of the application)
# HTML pages are called templates in django
# 2. Install an app from a settings.py file in the configuration folder of the project
# 3. Create a template (html files) and static folders
# /index show a request
# A view is a function in django that returns a particular interface/a template
#A VIEW is a named block of code and its name should respond to what you have specified in the url

# Objective of the django module
# 1.Learn django and how to to apply it in our project and understand the architecture of django
# 1. To understand django conceppts
# 3.To be able to implement a django project mold,from a given problem

# Topics we shall explore
# Django installation using PIP
# How to create a valid project in django
# Virtual environments 
# How to create and install django and applications
# core operations in your applications eg initial migration,running the server,creating superusers
# Details of the MTV model templates view or model view controller
# URL patterns
# Views in details eg class-based views and function based views
# models or databasing in django in details
# forms
# intoduction to django templating

# library
# difference between inbuilt libraries and external libraries/third party libraries
# python web development libraries you know flask,django,pyramid
# django installation using pip
# django installation
# creating  a django project
# creating a django app
# migrating database
# creating superuser
# start app,stop and run the server
# understand http requests and their responses
# understand django url patterns
# understand the relationship between django views and urls
# understand the relaaationship between django views and templates
# understand the term static files
# serve an html page using django
# when a webbrowser wants to receive a page from a webserver ,it uses the method get meaning get me access
# Get is for receieving data while post is for sending and processing data
# Relationship btn MVT is the arrangement of things in django  
# 


#Recommended tools
# vs code
# python
# Google chrome
# Github
# python intellicode extension
# Error lens exte

# Learning Path recommendations
#Explain technical terms in non-technical ways
# Principle of automation
# Learning Procedure and Methods
# Flexibility
# Plan
# Showcase
# Break and Learn
# Progress over perfection
# Communication and research

#Virtual Environment
# Installation of the virtual environment
-pip install virtual environment
-pip3 install virtual environment
-python3 -m pip install virtual environment
-




#Creating a virtual environment
-python -m venv [foldername]
-python -m venv venv
-py -m venv venv
# This step is only done once per project

#Active the virtual env
# For windows 

#Forms

# Name attributes 


#Recommendations
#These are meant 




