
from datetime import timedelta
from feast import Entity, FeatureView, FileSource, Field
from feast.types import Float32, Int64

career_skill = Entity(
    name="career_skill",
    join_keys=["skill_id"],
    description="Academic and industry skill entity"
)

skill_source = FileSource(
    name="career_skill_source",
    path="data/skill_features.parquet",
    timestamp_field="event_timestamp",
)

career_skill_features = FeatureView(
    name="career_skill_features",
    entities=[career_skill],
    ttl=timedelta(days=3650),
    schema=[
        Field(name="curriculum_alignment", dtype=Float32),
        Field(name="market_pressure", dtype=Float32),
        Field(name="hands_on_index", dtype=Float32),
        Field(name="placement_readiness", dtype=Float32),
        Field(name="student_proficiency", dtype=Int64),
        Field(name="projects_completed", dtype=Int64),
        Field(name="certifications", dtype=Int64),
        Field(name="skill_gap_flag", dtype=Int64),
    ],
    source=skill_source,
)
