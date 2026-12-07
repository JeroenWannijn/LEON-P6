"""
Shared settings for the run-udp notebooks, so every step processes the same area.

Reproduces batch job j-2612031036064f8787a88e60977f1c82 (s1_logistic_processing on CDSE).
"""

SPATIAL_EXTENT = {
    "west": 31.308443843360337,
    "south": 2.623891838081352,
    "east": 32.41611069386679,
    "north": 3.64003988280337,
}

S1_ORBIT_STATE = "descending"
S1_RELATIVE_ORBIT = 123

JOB_OPTIONS = {
    "executor-memory": "4G",
    "executor-memoryOverhead": "4G",
    "python-memory": "disable",
}
