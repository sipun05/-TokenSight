"""
Database models for TokenSight AI
"""

from sqlalchemy import Column, String, Text, DateTime, Integer, Float, JSON, Boolean, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime

Base = declarative_base()


class User(Base):
    """User model"""
    __tablename__ = "users"
    
    id = Column(String, primary_key=True)
    email = Column(String, unique=True, index=True)
    name = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    projects = relationship("Project", back_populates="user")
    memories = relationship("Memory", back_populates="user")
    workflows = relationship("Workflow", back_populates="user")


class Project(Base):
    """Project model"""
    __tablename__ = "projects"
    
    id = Column(String, primary_key=True)
    user_id = Column(String, ForeignKey("users.id"))
    name = Column(String)
    description = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    user = relationship("User", back_populates="projects")
    reports = relationship("Report", back_populates="project")
    tasks = relationship("Task", back_populates="project")


class Report(Base):
    """Report model"""
    __tablename__ = "reports"
    
    id = Column(String, primary_key=True)
    project_id = Column(String, ForeignKey("projects.id"))
    title = Column(String)
    content = Column(Text)
    findings = Column(JSON)
    recommendations = Column(JSON)
    status = Column(String)  # draft, published
    format = Column(String)  # pdf, docx, html
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    project = relationship("Project", back_populates="reports")


class Task(Base):
    """Task model"""
    __tablename__ = "tasks"
    
    id = Column(String, primary_key=True)
    project_id = Column(String, ForeignKey("projects.id"))
    name = Column(String)
    description = Column(Text)
    status = Column(String)  # pending, running, completed, failed
    progress = Column(Integer, default=0)
    metadata = Column(JSON)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    project = relationship("Project", back_populates="tasks")


class Document(Base):
    """Document model"""
    __tablename__ = "documents"
    
    id = Column(String, primary_key=True)
    project_id = Column(String, ForeignKey("projects.id"))
    title = Column(String)
    content = Column(Text)
    source = Column(String)
    file_path = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Metadata
    metadata = Column(JSON)


class Memory(Base):
    """Memory model for storing user context"""
    __tablename__ = "memories"
    
    id = Column(String, primary_key=True)
    user_id = Column(String, ForeignKey("users.id"))
    content = Column(Text)
    memory_type = Column(String)  # preference, report, analysis, workflow
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    user = relationship("User", back_populates="memories")


class Workflow(Base):
    """Workflow model"""
    __tablename__ = "workflows"
    
    id = Column(String, primary_key=True)
    user_id = Column(String, ForeignKey("users.id"))
    name = Column(String)
    description = Column(Text)
    trigger = Column(String)  # schedule, event
    schedule = Column(String)  # cron expression
    actions = Column(JSON)
    enabled = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    user = relationship("User", back_populates="workflows")


class Notification(Base):
    """Notification model"""
    __tablename__ = "notifications"
    
    id = Column(String, primary_key=True)
    user_id = Column(String)
    channel = Column(String)  # email, slack, telegram, discord
    content = Column(Text)
    read = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)


class TokenUsageLog(Base):
    """Persisted token usage log — mirrors in-memory TokenUsageRecord."""
    __tablename__ = "token_usage_logs"

    id = Column(String, primary_key=True)
    session_id = Column(String, index=True)
    agent_name = Column(String)
    task_type = Column(String)
    model_used = Column(String)
    model_display_name = Column(String)
    provider = Column(String)
    input_tokens = Column(Integer, default=0)
    output_tokens = Column(Integer, default=0)
    total_tokens = Column(Integer, default=0)
    duration_ms = Column(Float, default=0.0)
    cached = Column(Boolean, default=False)
    actual_cost_usd = Column(Float, default=0.0)
    baseline_cost_usd = Column(Float, default=0.0)
    saved_usd = Column(Float, default=0.0)
    created_at = Column(DateTime, default=datetime.utcnow)


class TokenSessionSummary(Base):
    """Aggregated per-session token summary for quick dashboard queries."""
    __tablename__ = "token_session_summaries"

    id = Column(String, primary_key=True)
    session_id = Column(String, unique=True, index=True)
    query = Column(Text)
    total_input_tokens = Column(Integer, default=0)
    total_output_tokens = Column(Integer, default=0)
    total_tokens = Column(Integer, default=0)
    total_cost_usd = Column(Float, default=0.0)
    baseline_cost_usd = Column(Float, default=0.0)
    total_saved_usd = Column(Float, default=0.0)
    savings_percentage = Column(Float, default=0.0)
    call_count = Column(Integer, default=0)
    agents_used = Column(JSON)     # list of agent names
    models_used = Column(JSON)     # list of model ids
    agent_breakdown = Column(JSON)
    model_breakdown = Column(JSON)
    created_at = Column(DateTime, default=datetime.utcnow)
