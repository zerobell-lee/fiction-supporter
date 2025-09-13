# Design Document

## Overview

Fiction Supporter is designed as a microservices-based full-stack application with a clear separation between backend API services and frontend user interface. The system emphasizes flexibility, scalability, and user experience through modern web technologies and AI integration.

## Architecture

### High-Level Architecture

```mermaid
graph TB
    subgraph "Frontend Layer"
        UI[Next.js Frontend]
        Editor[Rich Text Editor]
        Viz[Visualization Components]
    end
    
    subgraph "Backend Layer"
        API[FastAPI Backend]
        Auth[Authentication Service]
        LLM[LLM Integration Service]
    end
    
    subgraph "Data Layer"
        DB[(PostgreSQL)]
        Cache[(Redis)]
        Vector[(Vector Store)]
    end
    
    subgraph "External Services"
        OpenAI[OpenAI API]
        Other[Other LLM Services]
    end
    
    UI --> API
    Editor --> API
    Viz --> API
    API --> DB
    API --> Cache
    LLM --> OpenAI
    LLM --> Other
    API --> LLM
    
    Vector -.-> API
```

### Technology Stack

- **Backend**: Python 3.11+, FastAPI, SQLAlchemy, Pydantic
- **Database**: PostgreSQL (primary), Redis (caching/sessions)
- **Frontend**: Next.js 14+, TypeScript, Tailwind CSS
- **Visualization**: D3.js, React Flow, Cytoscape.js
- **LLM Integration**: OpenAI API, Anthropic Claude (future)
- **Vector Storage**: Pinecone or Weaviate (future enhancement)

## Components and Interfaces

### Backend Components

#### 1. Core API Service (`/api/v1/`)

**Material Management**
- `POST /materials` - Create new material
- `GET /materials` - List materials with filtering
- `PUT /materials/{id}` - Update material
- `DELETE /materials/{id}` - Delete material
- `GET /materials/{id}/relationships` - Get material relationships

**Story Structure Management**
- `POST /sagas` - Create saga
- `GET /sagas` - List user's sagas
- `POST /sagas/{id}/books` - Create book in saga
- `POST /books/{id}/chapters` - Create chapter in book
- `POST /chapters/{id}/scenes` - Create scene in chapter

**Content Management**
- `PUT /scenes/{id}/content` - Update scene content
- `POST /scenes/{id}/materials` - Associate materials with scene
- `GET /scenes/{id}` - Get scene with associated materials

**AI Integration**
- `POST /ai/complete` - Request auto-completion
- `POST /ai/suggest-materials` - Get material suggestions

#### 2. Authentication Service

**User Management**
- JWT-based authentication
- User preferences and settings storage
- Writing style preferences management

#### 3. LLM Integration Service

**Prompt Management**
- Context building from materials and story data
- Style preference integration
- Response processing and formatting

### Frontend Components

#### 1. Layout Components
- **AppLayout**: Main application shell with navigation
- **Sidebar**: Material browser and story structure navigator
- **Toolbar**: Writing tools and formatting options

#### 2. Editor Components
- **SceneEditor**: Rich text editor for scene content
- **MaterialPanel**: Associated materials display and management
- **AutoCompleteButton**: AI assistance trigger

#### 3. Visualization Components
- **RelationshipGraph**: Interactive character relationship visualization
- **MaterialMap**: Visual organization of story materials
- **StoryStructureTree**: Hierarchical story navigation

#### 4. Management Components
- **MaterialManager**: CRUD operations for materials
- **RelationshipEditor**: Define and edit character relationships
- **StylePreferences**: Writing style configuration

## Data Models

### Core Entities

```python
# User Model
class User:
    id: UUID
    email: str
    username: str
    created_at: datetime
    writing_style_preferences: dict

# Material Model
class Material:
    id: UUID
    user_id: UUID
    name: str
    type: MaterialType  # CHARACTER, LOCATION, CONCEPT, OTHER
    description: str
    attributes: dict  # Flexible JSON field for type-specific data
    created_at: datetime
    updated_at: datetime

# Relationship Model
class Relationship:
    id: UUID
    user_id: UUID
    material_a_id: UUID
    material_b_id: UUID
    relationship_type: str
    description: str
    strength: int  # 1-10 scale
    created_at: datetime

# Story Structure Models
class Saga:
    id: UUID
    user_id: UUID
    title: str
    description: str
    created_at: datetime

class Book:
    id: UUID
    saga_id: UUID
    title: str
    description: str
    order_index: int
    created_at: datetime

class Chapter:
    id: UUID
    book_id: UUID
    title: str
    description: str
    order_index: int
    created_at: datetime

class Scene:
    id: UUID
    chapter_id: UUID
    title: str
    content: str
    summary: str
    order_index: int
    created_at: datetime
    updated_at: datetime

# Scene-Material Association
class SceneMaterial:
    scene_id: UUID
    material_id: UUID
    relevance_note: str
    created_at: datetime
```

### Database Schema Considerations

- Use UUIDs for all primary keys to support distributed systems
- Implement soft deletes for important entities
- Add indexes on frequently queried fields (user_id, created_at)
- Use JSONB fields for flexible attribute storage in PostgreSQL

## Error Handling

### Backend Error Handling

1. **Validation Errors**: Pydantic models provide automatic validation
2. **Database Errors**: SQLAlchemy exception handling with rollback
3. **External API Errors**: Retry logic for LLM service calls
4. **Authentication Errors**: JWT validation and refresh token handling

```python
# Example error response format
{
    "error": {
        "code": "VALIDATION_ERROR",
        "message": "Invalid material type",
        "details": {
            "field": "type",
            "allowed_values": ["CHARACTER", "LOCATION", "CONCEPT", "OTHER"]
        }
    }
}
```

### Frontend Error Handling

1. **Network Errors**: Retry mechanisms and offline indicators
2. **Validation Errors**: Real-time form validation
3. **LLM Service Errors**: Graceful degradation with manual editing fallback
4. **State Management**: Error boundaries and recovery mechanisms

## Testing Strategy

### Backend Testing

1. **Unit Tests**: Individual function and method testing
   - Material CRUD operations
   - Relationship management logic
   - LLM prompt generation

2. **Integration Tests**: API endpoint testing
   - Full request/response cycles
   - Database integration
   - Authentication flows

3. **End-to-End Tests**: Complete user workflows
   - Story creation and editing
   - AI auto-completion flows
   - Material management workflows

### Frontend Testing

1. **Component Tests**: Individual React component testing
   - Editor functionality
   - Visualization components
   - Form interactions

2. **Integration Tests**: Component interaction testing
   - Editor-to-API communication
   - State management flows
   - Navigation and routing

3. **Visual Regression Tests**: UI consistency testing
   - Screenshot comparisons
   - Cross-browser compatibility
   - Responsive design validation

### Performance Testing

1. **Load Testing**: API performance under concurrent users
2. **Database Performance**: Query optimization and indexing
3. **Frontend Performance**: Bundle size and rendering optimization
4. **LLM Integration**: Response time and rate limiting

### Security Testing

1. **Authentication Testing**: JWT security and session management
2. **Authorization Testing**: User data isolation
3. **Input Validation**: SQL injection and XSS prevention
4. **API Security**: Rate limiting and CORS configuration