"""Pydantic models for Intervals.icu API responses."""

from datetime import datetime
from typing import Any, Literal

from pydantic import AliasChoices, BaseModel, ConfigDict, Field

# Type aliases for common enums
ActivityType = Literal["Ride", "Run", "Swim", "Walk", "Hike", "VirtualRide", "VirtualRun", "Other"]
EventCategory = Literal["WORKOUT", "NOTE", "RACE", "GOAL"]


# ==================== Athlete Models ====================


class SportSettings(BaseModel):
    """Sport-specific settings for an athlete."""

    id: int
    types: list[str] = Field(default_factory=list[str])
    ftp: int | None = None
    indoor_ftp: int | None = None
    lthr: int | None = None
    max_hr: int | None = None
    # Stored by the API in meters per second, regardless of pace_units.
    threshold_pace: float | None = None
    pace_units: str | None = None


class Athlete(BaseModel):
    """Full athlete profile information."""

    id: str
    name: str
    email: str | None = None
    weight: float | None = None
    dob: str | None = None
    sex: str | None = None
    created: datetime | None = None
    ctl: float | None = None
    atl: float | None = None
    tsb: float | None = None
    ramp_rate: float | None = None
    # The athlete endpoint is the one place the API uses camelCase for this.
    sport_settings: list[SportSettings] = Field(
        default_factory=list[SportSettings],
        validation_alias=AliasChoices("sportSettings", "sport_settings"),
    )


class AthleteProfile(BaseModel):
    """Simplified athlete profile."""

    id: str
    name: str
    email: str | None = None
    weight: float | None = None
    ctl: float | None = None
    atl: float | None = None
    tsb: float | None = None


# ==================== Activity Models ====================


class StrengthSet(BaseModel):
    """A set in a strength exercise."""

    type: str | None = None
    reps: int | None = None
    reps_max: int | None = None
    seconds: int | None = None
    meters: float | None = None
    kg: float | None = None
    rpe: float | None = None
    start_at: int | None = None
    done_at: int | None = None
    rest_end_at: int | None = None


class StrengthExercise(BaseModel):
    """An exercise in a strength activity."""

    id: str | None = None
    external_id: str | None = None
    name: str | None = None
    measure: str | None = None
    category: str | None = None
    muscles: list[str] = Field(default_factory=list[str])
    secondary: list[str] = Field(default_factory=list[str])
    per_side: bool | None = None
    superset: str | None = None
    rest: int | None = None
    note: str | None = None
    sets: list[StrengthSet] = Field(default_factory=list[StrengthSet])
    implements: int | None = None


class Strength(BaseModel):
    """Strength workout data attached to an activity."""

    source: str | None = None
    external_id: str | None = None
    exercises: list[StrengthExercise] = Field(default_factory=list[StrengthExercise])


class ActivitySummary(BaseModel):
    """Summary representation of an activity (for lists)."""

    id: str
    start_date_local: datetime
    name: str | None = None
    type: str | None = None
    distance: float | None = None
    moving_time: int | None = None
    elapsed_time: int | None = None
    total_elevation_gain: float | None = None
    average_speed: float | None = None
    average_heartrate: int | None = None
    average_watts: int | None = None
    normalized_power: int | None = None
    average_cadence: float | None = None
    icu_training_load: int | None = None
    icu_intensity: float | None = None
    source: str | None = None


class Activity(ActivitySummary):
    """Detailed activity with full information."""

    athlete_id: str | None = None
    description: str | None = None
    calories: int | None = None
    carbs_ingested: int | None = None
    device_name: str | None = None
    max_heartrate: int | None = None
    max_speed: float | None = None
    max_watts: int | None = None
    max_cadence: float | None = None
    weighted_average_watts: int | None = None
    variability_index: float | None = None
    efficiency_factor: float | None = None
    tss: float | None = None
    hrss: float | None = None
    trimp: float | None = None
    feel: int | None = None
    perceived_exertion: int | None = None
    compliance: float | None = None
    avg_lr_balance: float | None = None
    commute: bool | None = None
    trainer: bool | None = None
    indoor: bool | None = None
    analyzed: str | None = None
    kg_lifted: float | None = None
    strength_only: bool | None = Field(
        None,
        validation_alias=AliasChoices("strengthOnly", "strength_only"),
    )
    strength: Strength | None = None


class ActivitySearchResult(BaseModel):
    """Search result for activities."""

    id: str
    name: str | None = None
    start_date_local: datetime
    type: str | None = None
    distance: float | None = None
    moving_time: int | None = None


# ==================== Wellness Models ====================


class Wellness(BaseModel):
    """Wellness record with health metrics."""

    id: str  # ISO-8601 date
    weight: float | None = None
    resting_hr: int | None = Field(None, alias="restingHR")
    hrv: float | None = None
    hrv_sdnn: float | None = Field(None, alias="hrvSDNN")
    sleep_secs: int | None = Field(None, alias="sleepSecs")
    sleep_quality: int | None = Field(None, alias="sleepQuality")
    sleep_score: float | None = Field(None, alias="sleepScore")
    avg_sleeping_hr: float | None = Field(None, alias="avgSleepingHR")
    fatigue: int | None = None
    soreness: int | None = None
    stress: int | None = None
    mood: int | None = None
    motivation: int | None = None
    injury: int | None = None
    spo2: float | None = None
    respiration: float | None = None
    hydration: int | None = None
    hydration_volume: float | None = Field(None, alias="hydrationVolume")
    kcal_consumed: int | None = Field(None, alias="kcalConsumed")
    menstrual_phase: str | None = Field(None, alias="menstrualPhase")
    systolic: int | None = None
    diastolic: int | None = None
    blood_glucose: float | None = Field(None, alias="bloodGlucose")
    lactate: float | None = None
    body_fat: float | None = Field(None, alias="bodyFat")
    readiness: float | None = None
    baevsky_si: float | None = Field(None, alias="baevskySI")
    steps: int | None = None
    comments: str | None = None
    ctl: float | None = None
    atl: float | None = None
    tsb: float | None = None  # Training Stress Balance
    ctl_load: float | None = Field(None, alias="ctlLoad")
    atl_load: float | None = Field(None, alias="atlLoad")
    ramp_rate: float | None = Field(None, alias="rampRate")
    updated: datetime | None = None

    model_config = ConfigDict(populate_by_name=True)


# ==================== Event/Calendar Models ====================


class Event(BaseModel):
    """Calendar event (planned workout, note, race, etc.)."""

    id: int
    start_date_local: str  # ISO-8601 date
    category: str | None = None  # WORKOUT, NOTE, RACE, GOAL
    name: str | None = None
    description: str | None = None
    type: str | None = None
    distance: float | None = None
    distance_target: float | None = None
    moving_time: int | None = None
    icu_training_load: int | None = Field(None, alias="icu_training_load")
    icu_intensity: float | None = Field(None, alias="icu_intensity")
    icu_atl: float | None = Field(None, alias="icu_atl")
    icu_ctl: float | None = Field(None, alias="icu_ctl")
    joules: int | None = None
    joules_above_ftp: int | None = Field(None, alias="joules_above_ftp")
    color: str | None = None
    hide_from_athlete: bool | None = Field(None, alias="hide_from_athlete")
    athlete_cannot_edit: bool | None = Field(None, alias="athlete_cannot_edit")
    external_id: str | None = Field(None, alias="external_id")
    created_by_id: str | None = Field(None, alias="created_by_id")

    model_config = ConfigDict(populate_by_name=True)


# ==================== Workout Library Models ====================


class Workout(BaseModel):
    """Workout from library."""

    id: int
    athlete_id: str | None = Field(None, alias="athlete_id")
    name: str | None = None
    description: str | None = None
    folder_id: int | None = Field(None, alias="folder_id")
    moving_time: int | None = Field(None, alias="moving_time")
    distance: float | None = None
    icu_training_load: int | None = Field(None, alias="icu_training_load")
    icu_intensity: float | None = Field(None, alias="icu_intensity")
    joules: int | None = None
    joules_above_ftp: int | None = Field(None, alias="joules_above_ftp")
    indoor: bool | None = None
    color: str | None = None
    type: str | None = None

    model_config = ConfigDict(populate_by_name=True)


class Folder(BaseModel):
    """Workout folder or training plan."""

    id: int
    athlete_id: str | None = Field(None, alias="athlete_id")
    name: str | None = None
    description: str | None = None
    num_workouts: int | None = Field(None, alias="num_workouts")
    start_date_local: str | None = Field(None, alias="start_date_local")
    duration_weeks: int | None = Field(None, alias="duration_weeks")
    hours_per_week_min: int | None = Field(None, alias="hours_per_week_min")
    hours_per_week_max: int | None = Field(None, alias="hours_per_week_max")

    model_config = ConfigDict(populate_by_name=True)


# ==================== Power Curve Models ====================


class DataCurvePt(BaseModel):
    """Single point on a power/HR/pace curve (normalized from API parallel arrays)."""

    secs: int  # Duration in seconds
    watts: int | None = None  # For power curves
    bpm: int | None = None  # For HR curves
    pace: float | None = None  # For pace curves (min/km)
    src_activity_id: str | None = None  # Activity where this effort occurred
    date: str | None = None  # Not provided per-point by API, always None


class DataCurve(BaseModel):
    """A single curve from the API with parallel secs/values arrays."""

    id: str | None = None
    label: str | None = None
    secs: list[int] = Field(default_factory=list)
    values: list[int] = Field(default_factory=list)
    activity_id: list[str] = Field(default_factory=list)
    start_date_local: str | None = None
    end_date_local: str | None = None

    model_config = ConfigDict(extra="ignore")


class DataCurveSet(BaseModel):
    """Response wrapper for power/hr/pace curve endpoints."""

    curves: list[DataCurve] = Field(default_factory=list, alias="list")

    model_config = ConfigDict(extra="ignore", populate_by_name=True)

    def to_curve_pts(self, value_field: str = "watts") -> list[DataCurvePt]:
        """Convert the first curve's parallel arrays to DataCurvePt list."""
        if not self.curves:
            return []
        curve = self.curves[0]
        pts = []
        for i, (sec, val) in enumerate(zip(curve.secs, curve.values, strict=False)):
            activity_id = curve.activity_id[i] if i < len(curve.activity_id) else None
            kwargs: dict[str, Any] = {"secs": sec, "src_activity_id": activity_id}
            kwargs[value_field] = val
            pts.append(DataCurvePt(**kwargs))
        return pts


class PowerCurve(BaseModel):
    """Power curve data, normalized to list of DataCurvePt."""

    data: list[DataCurvePt] = Field(default_factory=list)


class HRCurve(BaseModel):
    """Heart rate curve data, normalized to list of DataCurvePt."""

    data: list[DataCurvePt] = Field(default_factory=list)


class PaceCurve(BaseModel):
    """Pace curve data, normalized to list of DataCurvePt."""

    data: list[DataCurvePt] = Field(default_factory=list)


# ==================== Training Plan Models ====================


class AthleteTrainingPlan(BaseModel):
    """Athlete's current training plan."""

    athlete_id: str | None = Field(None, alias="athlete_id")
    folder_id: int | None = Field(None, alias="folder_id")
    plan_name: str | None = Field(None, alias="plan_name")
    start_date_local: str | None = Field(None, alias="start_date_local")
    end_date_local: str | None = Field(None, alias="end_date_local")
    weeks_remaining: int | None = Field(None, alias="weeks_remaining")

    model_config = ConfigDict(populate_by_name=True)


# ==================== Generic Response Models ====================


class APIError(BaseModel):
    """Error response from API."""

    message: str
    status_code: int | None = None


# ==================== Supporting Models ====================


class FitnessSummary(BaseModel):
    """Custom model for aggregated fitness metrics."""

    ctl: float | None = None  # Chronic Training Load (Fitness)
    atl: float | None = None  # Acute Training Load (Fatigue)
    tsb: float | None = None  # Training Stress Balance (Form)
    ramp_rate: float | None = None  # Rate of fitness change
    date: str | None = None
    interpretation: dict[str, Any] = Field(default_factory=dict)


# ==================== Activity Interval Models ====================


class Interval(BaseModel):
    """Activity interval data."""

    id: int | None = None
    type: str | None = None  # "WORK" or "RECOVERY"
    label: str | None = None
    start_index: int | None = None
    end_index: int | None = None
    start_time: int | None = None  # Start time in seconds from activity start
    end_time: int | None = None  # End time in seconds from activity start
    moving_time: int | None = None  # Duration excluding pauses
    elapsed_time: int | None = None  # Total duration including pauses
    distance: float | None = None
    average_watts: int | None = None
    weighted_average_watts: int | None = None  # Normalized power equivalent
    max_watts: int | None = None
    min_watts: int | None = None
    average_heartrate: int | None = None
    max_heartrate: int | None = None
    min_heartrate: int | None = None
    average_cadence: float | None = None
    average_speed: float | None = None
    total_elevation_gain: float | None = None
    training_load: float | None = None
    decoupling: float | None = None  # Pw:HR (or Pace:HR) drift, % first half vs second half
    group_id: str | None = None

    model_config = ConfigDict(extra="ignore", populate_by_name=True)


class IntervalsDTO(BaseModel):
    """Response wrapper for activity intervals endpoint."""

    id: str | None = None
    analyzed: str | None = None
    icu_intervals: list["Interval"] | None = Field(default=None)
    icu_groups: list[dict[str, Any]] | None = Field(default=None)

    model_config = ConfigDict(extra="ignore", populate_by_name=True)


# ==================== Activity Streams Models ====================


class ActivityStreams(BaseModel):
    """Time-series data streams for an activity."""

    watts: list[int | None] | None = None
    heartrate: list[int | None] | None = None
    cadence: list[int | None] | None = None
    velocity_smooth: list[float | None] | None = None
    altitude: list[float | None] | None = None
    distance: list[float | None] | None = None
    time: list[int | None] | None = None
    latlng: list[list[float] | None] | None = None
    temp: list[int | None] | None = None
    moving: list[bool | None] | None = None
    grade_smooth: list[float | None] | None = None


# ==================== Best Efforts Models ====================


class BestEffort(BaseModel):
    """Best effort for a specific duration (matches Effort schema from API)."""

    start_index: int | None = None
    end_index: int | None = None
    average: float | None = None  # Average value for the requested stream
    duration: int | None = None  # Duration in seconds
    distance: float | None = None

    model_config = ConfigDict(extra="ignore")


class BestEffortsResponse(BaseModel):
    """Response wrapper for best-efforts endpoint."""

    efforts: list["BestEffort"] = Field(default_factory=list)

    model_config = ConfigDict(extra="ignore")


# ==================== Gear Models ====================


class GearReminder(BaseModel):
    """Gear maintenance reminder."""

    id: int
    text: str | None = None
    distance_alert: float | None = Field(None, alias="distance_alert")
    time_alert: int | None = Field(None, alias="time_alert")
    due_distance: float | None = Field(None, alias="due_distance")
    due_time: int | None = Field(None, alias="due_time")
    is_due: bool | None = Field(None, alias="is_due")
    snoozed_until: str | None = Field(None, alias="snoozed_until")

    model_config = ConfigDict(populate_by_name=True)


class Gear(BaseModel):
    """Gear/equipment item."""

    id: str
    athlete_id: str | None = Field(None, alias="athlete_id")
    name: str | None = None
    brand: str | None = None
    model: str | None = None
    gear_type: str | None = Field(None, alias="gear_type")  # e.g., "BIKE", "SHOE"
    active: bool | None = None
    primary: bool | None = None
    distance: float | None = None  # Total distance in meters
    moving_time: int | None = Field(None, alias="moving_time")  # Total time in seconds
    activity_count: int | None = Field(None, alias="activity_count")
    reminders: list[GearReminder] = Field(default_factory=list[GearReminder])

    model_config = ConfigDict(populate_by_name=True)


# ==================== Histogram Models ====================


class HistogramBin(BaseModel):
    """Single bin in a histogram."""

    min: float  # Minimum value for this bin
    max: float  # Maximum value for this bin
    count: int  # Number of data points in this bin
    secs: int | None = None  # Time spent in this bin (seconds)


class Histogram(BaseModel):
    """Histogram data for activity metrics."""

    bins: list[HistogramBin] = Field(default_factory=list[HistogramBin])
    total_count: int | None = None
    total_secs: int | None = None
