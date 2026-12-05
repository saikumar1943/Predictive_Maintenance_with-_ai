from django.db import models


class Prediction(models.Model):
    
    machine_type = models.CharField(max_length=1)

    air_temperature = models.FloatField()
    process_temperature = models.FloatField()
    rotational_speed = models.IntegerField()
    torque = models.FloatField()
    tool_wear = models.IntegerField()

    prediction = models.CharField(max_length=50)

    failure_type = models.CharField(
        max_length=100,
        default="None"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.machine_type} - {self.prediction}"