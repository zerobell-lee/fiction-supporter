# Fiction Supporter

A full-stack web application designed to assist writers in creating novels and scenarios. Built with FastAPI (Python) backend and Next.js (TypeScript) frontend.

## Features

- **Scene Management**: Create, edit, and organize story scenes
- **Material Management**: Manage characters, locations, concepts, and other story elements
- **Story Structure**: Organize content in hierarchical structure (Saga > Book > Chapter > Scene)
- **AI Integration**: Get AI-powered writing assistance and auto-completion
- **Relationship Mapping**: Define and visualize character relationships
- **Writing Style Preferences**: Customize AI suggestions to match your writing style

## Technology Stack

### Backend
- **Framework**: FastAPI
- **Language**: Python 3.11+
- **Database**: SQLite (development), PostgreSQL (production)
- **ORM**: SQLAlchemy
- **Validation**: Pydantic

### Frontend
- **Framework**: Next.js 14+
- **Language**: TypeScript
- **Styling**: Tailwind CSS
- **State Management**: React Context (planned)

## Development Setup

### Prerequisites
- Docker and Docker Compose
- Python 3.11+ (for local development)
- Node.js 18+ (for local development)

### Quick Start with Docker

1. Clone the repository
2. Run the application:
   ```bash
   docker-compose up --build
   ```

3. Access the application:
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - API Documentation: http://localhost:8000/docs

### Local Development

#### Backend Setup
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

#### Frontend Setup
```bash
cd frontend
npm install
npm run dev
```

## Project Structure

```
fiction-supporter/
├── backend/                 # FastAPI backend
│   ├── app/                # Application modules
│   ├── main.py            # FastAPI application entry point
│   ├── requirements.txt   # Python dependencies
│   └── Dockerfile         # Backend Docker configuration
├── frontend/               # Next.js frontend
│   ├── app/               # Next.js app directory
│   ├── components/        # React components (to be added)
│   ├── package.json       # Node.js dependencies
│   └── Dockerfile         # Frontend Docker configuration
├── docker-compose.yml     # Development environment setup
└── README.md             # This file
```

## Development Phases

This project follows an MVP (Minimum Viable Product) approach:

### MVP Phase 1: Basic Writing Environment ✅
- [x] Project setup and basic structure
- [ ] Core scene management
- [ ] Basic text editor
- [ ] API integration

### MVP Phase 2: Material Management
- [ ] Material CRUD operations
- [ ] Scene-material associations
- [ ] Basic material UI

### MVP Phase 3: Story Structure
- [ ] Hierarchical story organization
- [ ] Navigation and breadcrumbs
- [ ] Story structure management

### MVP Phase 4: AI Integration
- [ ] LLM integration
- [ ] Auto-completion features
- [ ] Writing style preferences

## API Documentation

Once the backend is running, visit http://localhost:8000/docs for interactive API documentation.

## Contributing

This project is in active development. Please refer to the implementation plan in `.kiro/specs/fiction-supporter/tasks.md` for current development priorities.

## License

This project is for educational and development purposes.