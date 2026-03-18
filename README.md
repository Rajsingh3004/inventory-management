# inventory-management
This is a demo of simple inventory system
 Inventory Management SystemA modern, full-stack Inventory Management System built with FastAPI (Backend) and React (Frontend). This application allows users to manage products efficiently with full CRUD (Create, Read, Update, Delete) capabilities and real-time database integration using MySQL.✨ FeaturesFull CRUD Support: Add, view, update, and delete products seamlessly.Dynamic UI: Responsive dashboard built with React and Lucide-React icons.Data Validation: Robust backend validation using Pydantic and SQLAlchemy.Database Integration: Persistent storage with MySQL and SQLAlchemy ORM.CORS Enabled: Pre-configured to communicate securely between frontend and backend.🛠️ Tech StackBackendFastAPI: High-performance Python web framework.SQLAlchemy: SQL Toolkit and Object-Relational Mapper.MySQL: Relational database for data persistence.PyMySQL: Pure-Python MySQL client.FrontendReact.js: Component-based UI library.Axios: Promise-based HTTP client for API requests.Lucide-React: For beautiful and consistent iconography.Vite: Fast build tool for the frontend.📂 Project StructurePlaintext├── backend/
│   ├── main.py          # FastAPI app & API endpoints
│   ├── models.py        # SQLAlchemy database models
│   ├── schemas.py       # Pydantic data schemas
│   └── database.py      # Database connection configuration
└── frontend/
    ├── src/
    │   └── App.jsx      # Main React application logic
    ├── package.json     # Frontend dependencies
    └── vite.config.js   # Vite configuration
⚙️ Installation & Setup1. Backend ConfigurationEnsure you have Python 3.8+ and MySQL installed.Bash# Navigate to backend directory
cd backend

# Install required packages
pip install fastapi uvicorn sqlalchemy pymysql pydantic

# Create a database named 'inventory_db' in MySQL
# Update the DATABASE_URL in database.py:
# DATABASE_URL = "mysql+pymysql://<user>:<password>@localhost:3306/inventory_db"

# Run the server
uvicorn main:app --reload
The API will be live at: http://localhost:80002. Frontend ConfigurationEnsure you have Node.js installed.Bash# Navigate to frontend directory
cd frontend

# Install dependencies
npm install axios lucide-react

# Start the development server
npm run dev
The App will be live at: http://localhost:5173🔌 API DocumentationMethodEndpointDescriptionGET/Health check / Welcome messageGET/productsFetch all products from inventoryPOST/productsAdd a new product to inventoryPUT/products/{id}Update details of an existing productDELETE/products/{id}Remove a product from inventory
