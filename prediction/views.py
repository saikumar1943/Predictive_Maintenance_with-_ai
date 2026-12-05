

from django.shortcuts import render
from .models import Prediction
from .ai_service import ask_ai

from .ml_prediction import predict_machine_failure

def home(request):

    result = None
    ai_response = None

    if request.method == "POST":

        machine_type = request.POST.get("machine_type")

        air_temperature = float(
            request.POST.get("air_temperature")
        )

        process_temperature = float(
            request.POST.get("process_temperature")
        )

        rotational_speed = float(
            request.POST.get("rotational_speed")
        )

        torque = float(
            request.POST.get("torque")
        )

        tool_wear = float(
            request.POST.get("tool_wear")
        )

        # ML prediction
        result = predict_machine_failure(
            machine_type,
            air_temperature,
            process_temperature,
            rotational_speed,
            torque,
            tool_wear
        )

        # AI analysis
        if result["failure"]:
            
            ai_response = ask_ai(result["failure_type"])

            print("========== AI RESPONSE ==========")
            print(ai_response)
            print("=================================")
            

           

        # Save prediction
        
    return render(
        request,
        "prediction/index.html",
        {
            "result": result,
            "ai_response": ai_response,
        }
    )
def history(request):

    predictions = Prediction.objects.all().order_by('-created_at')

    return render(
        request,
        'prediction/history.html',
        {
            'predictions': predictions
        }
    )



Prediction.objects.all().order_by('-created_at')

from django.db.models import Count
def dashboard(request):

    total_predictions = Prediction.objects.count()

    failure_predictions = Prediction.objects.filter(
        prediction="Failure Detected"
    ).count()

    healthy_predictions = Prediction.objects.filter(
        prediction="No Failure"
    ).count()

    power_failures = Prediction.objects.filter(
        failure_type="Power Failure"
    ).count()

    tool_wear_failures = Prediction.objects.filter(
        failure_type="Tool Wear Failure"
    ).count()

    heat_failures = Prediction.objects.filter(
        failure_type="Heat Dissipation Failure"
    ).count()

    return render(
        request,
        "prediction/dashboard.html",
        {
            "total_predictions": total_predictions,
            "failure_predictions": failure_predictions,
            "healthy_predictions": healthy_predictions,
            "power_failures": power_failures,
            "tool_wear_failures": tool_wear_failures,
            "heat_failures": heat_failures,
        }
    )







    