from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Server, Metric, Alert
from asgiref.sync import async_to_sync
from channels.layers import get_channel_layer


@api_view(["POST"])
def receive_metrics(request):
    token = request.data.get("token")

    if not token:
        return Response({"error": "Token required"}, status=status.HTTP_400_BAD_REQUEST)

    try:
        server = Server.objects.get(api_token=token)
    except Server.DoesNotExist:
        return Response({"error": "Unauthorized"}, status=status.HTTP_403_FORBIDDEN)

    try:
        cpu = float(request.data.get("cpu", 0))
        memory = float(request.data.get("memory", 0))
        disk = float(request.data.get("disk", 0))
    except ValueError:
        return Response({"error": "Invalid metric values"}, status=status.HTTP_400_BAD_REQUEST)

    metric = Metric.objects.create(
        server=server,
        cpu_percent=cpu,
        memory_percent=memory,
        disk_percent=disk,
    )
    alerts = []

    if cpu > 80:
        alerts.append("High CPU usage")

    if memory > 85:
        alerts.append("High Memory usage")

    if disk > 90:
        alerts.append("Disk Almost Full")

    for message in alerts:
        Alert.objects.create(server=server, message=message)

    channel_layer = get_channel_layer()
    async_to_sync(channel_layer.group_send)(
        "metrics_group",
        {
            "type": "send_metrics",
            "data": {
                "server": server.name,
                "cpu": cpu,
                "memory": memory,
                "disk": disk,
            },
        },
    )

    return Response({"status": "ok"})
