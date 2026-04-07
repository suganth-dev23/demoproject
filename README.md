# FastAPI Application

## Execution Instructions

To run the FastAPI application using the Uvicorn web server, follow these steps:

1. **Install Uvicorn**: If you haven't already, you need to install Uvicorn. You can do this using pip:
   ```bash
   pip install uvicorn
   ```

2. **Navigate to the Project Directory**: Open your terminal and navigate to the directory where your FastAPI application is located.
   ```bash
   cd path/to/your/project
   ```

3. **Run the Application**: Use the following command to start the FastAPI application with Uvicorn:
   ```bash
   uvicorn main:app --reload
   ```
   Here, `main` is the name of your Python file (without the .py extension) and `app` is the FastAPI instance.

4. **Access the Application**: Once the server is running, you can access the application by navigating to `http://127.0.0.1:8000` in your web browser.

5. **API Documentation**: FastAPI automatically generates API documentation. You can access it at:
   - Swagger UI: `http://127.0.0.1:8000/docs`
   - Redoc: `http://127.0.0.1:8000/redoc`

This documentation provides a basic understanding of how to execute the FastAPI application using Uvicorn. Happy coding!