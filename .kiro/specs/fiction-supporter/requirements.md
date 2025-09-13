# Requirements Document

## Introduction

Fiction Supporter is a full-stack web application designed to assist writers in creating novels and scenarios. The application provides comprehensive tools for managing story materials (characters, locations, concepts), defining relationships between elements, and supporting both manual writing and AI-assisted auto-completion. The system uses a hierarchical story structure (Saga > Book > Chapter > Scene) and integrates with LLM services for intelligent content generation.

## Requirements

### Requirement 1

**User Story:** As a writer, I want to create and manage story materials (characters, locations, concepts) so that I can organize the building blocks of my fiction.

#### Acceptance Criteria

1. WHEN a user creates a new material THEN the system SHALL store it with a type (character, location, concept, other)
2. WHEN a user views materials THEN the system SHALL display them organized by type
3. WHEN a user edits a material THEN the system SHALL update the stored information
4. WHEN a user deletes a material THEN the system SHALL remove it from storage and update any references

### Requirement 2

**User Story:** As a writer, I want to define relationships between characters so that I can track complex interpersonal dynamics in my story.

#### Acceptance Criteria

1. WHEN a user creates a relationship THEN the system SHALL store the connection between two characters with a description
2. WHEN a user views character relationships THEN the system SHALL display them in a visual format
3. WHEN a user modifies a relationship THEN the system SHALL update the relationship data
4. IF a character is deleted THEN the system SHALL remove all associated relationships

### Requirement 3

**User Story:** As a writer, I want to organize my stories in a hierarchical structure (Saga > Book > Chapter > Scene) so that I can manage complex narratives effectively.

#### Acceptance Criteria

1. WHEN a user creates a saga THEN the system SHALL allow creation of books within it
2. WHEN a user creates a book THEN the system SHALL allow creation of chapters within it
3. WHEN a user creates a chapter THEN the system SHALL allow creation of scenes within it
4. WHEN a user navigates the hierarchy THEN the system SHALL display the structure clearly
5. WHEN a user deletes a parent element THEN the system SHALL handle child elements appropriately

### Requirement 4

**User Story:** As a writer, I want to write content in scenes and associate relevant materials so that I can maintain context and consistency.

#### Acceptance Criteria

1. WHEN a user writes in a scene THEN the system SHALL save the content
2. WHEN a user associates materials with a scene THEN the system SHALL store these references
3. WHEN a user views a scene THEN the system SHALL display associated materials as notes
4. WHEN a user edits scene content THEN the system SHALL preserve material associations

### Requirement 5

**User Story:** As a writer, I want to request AI auto-completion for specific parts of my writing so that I can overcome writer's block and generate ideas.

#### Acceptance Criteria

1. WHEN a user requests auto-completion THEN the system SHALL send a prompt to the LLM service
2. WHEN sending to LLM THEN the system SHALL include relevant characters, concepts, story summary, and future plot points
3. WHEN LLM responds THEN the system SHALL present the generated content to the user
4. WHEN user accepts generated content THEN the system SHALL integrate it into the scene

### Requirement 6

**User Story:** As a writer, I want to specify my preferred writing style so that AI-generated content matches my voice.

#### Acceptance Criteria

1. WHEN a user sets writing style preferences THEN the system SHALL store these settings
2. WHEN requesting auto-completion THEN the system SHALL include style preferences in the LLM prompt
3. WHEN user updates style preferences THEN the system SHALL apply them to future requests

### Requirement 7

**User Story:** As a writer, I want flexible visualization tools for materials and relationships so that I can understand my story's structure at a glance.

#### Acceptance Criteria

1. WHEN a user views materials THEN the system SHALL provide multiple visualization options
2. WHEN a user views relationships THEN the system SHALL display them in graph or network format
3. WHEN a user interacts with visualizations THEN the system SHALL allow navigation to detailed views
4. WHEN data changes THEN the system SHALL update visualizations accordingly

### Requirement 8

**User Story:** As a system administrator, I want the backend to use Python/FastAPI and frontend to use Next.js so that the application follows the specified technology stack.

#### Acceptance Criteria

1. WHEN the backend is implemented THEN it SHALL use Python and FastAPI framework
2. WHEN the frontend is implemented THEN it SHALL use Next.js framework
3. WHEN services communicate THEN they SHALL use RESTful API endpoints
4. WHEN data is stored THEN it SHALL use an appropriate database system

### Requirement 9

**User Story:** As a writer, I want the system to automatically suggest relevant materials for auto-completion so that I don't have to manually specify everything each time.

#### Acceptance Criteria

1. WHEN the system is enhanced with vector storage THEN it SHALL use embeddings to find relevant materials
2. WHEN a user requests auto-completion THEN the system SHALL automatically include contextually relevant materials
3. WHEN materials are suggested THEN the system SHALL allow user override of selections
4. WHEN embeddings are generated THEN the system SHALL store them for efficient retrieval