# src/agent/core/contracts.py
from pydantic import BaseModel, Field
import numpy as np
from typing import List, Optional, Dict, Any

class LatentState(BaseModel):
    step: int
    vector: List[float] = Field(..., description="Латентный вектор состояния s_t (dim=256)")
    telemetry_digest: Dict[str, float]

class MoodVector(BaseModel):
    valence: float = Field(..., ge=-1.0, le=1.0, description="Валентность настроения")
    arousal: float = Field(..., ge=0.0, le=1.0, description="Физиологическая активация")
    curiosity: float = Field(..., ge=0.0, le=1.0, description="Когнитивный тонус / любопытство")
    raw_vector: List[float] = Field(..., description="Полный латентный вектор m_t")

class MemoryQuery(BaseModel):
    projected_vector: List[float]
    mood_signature: List[float]
    top_k: int = 5

class MemoryRecord(BaseModel):
    id: str
    key_embedding: List[float]
    state_vector: List[float]
    action_vector: List[float]
    outcome_vector: List[float]
    mood_signature: List[float]
    surprise_at_write: float
    access_count: int = 0

class SurpriseSignal(BaseModel):
    scalar_surprise: float
    vector_surprise: List[float]
    memory_surprise: float
    environment_surprise: float

class EntropyState(BaseModel):
    policy_entropy: float
    epistemic_uncertainty: float
    target_temperature: float
    is_out_of_bounds: bool

class CausalRollout(BaseModel):
    simulated_actions: List[List[float]]
    predicted_states: List[List[float]]
    predicted_moods: List[List[float]]
    cumulative_utility: float
    plan_confidence: float

class ActionDecision(BaseModel):
    step: int
    action_vector: List[float]
    is_internal: bool
    temperature_used: float
    metadata: Dict[str, Any]

class MetacogAdjustment(BaseModel):
    learning_rate_scale: float = 1.0
    entropy_limits_shift: tuple[float, float] = (0.0, 0.0)
    force_homeostatic_reset: bool = False
    log_reason: Optional[str] = None
