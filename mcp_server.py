import os
from mcp.server.fastmcp import FastMCP
import boto3
from datetime import datetime, timedelta, timezone


# ============================================================
# MCP SERVER
# ============================================================

mcp = FastMCP("NeauraBuild AWS MCP")


# ============================================================
# AWS CONFIGURATION
# ============================================================

AWS_PROFILE = os.getenv("AWS_PROFILE")

AWS_REGION = (
    os.getenv("AWS_REGION")
    or os.getenv("AWS_DEFAULT_REGION")
    or "ap-south-1"
)

session_kwargs = {
    "region_name": AWS_REGION
}

# ============================================================
# AWS CREDENTIAL MODE
# ============================================================
#
# LOCAL:
# If AWS_PROFILE exists, use the configured AWS CLI profile.
#
# RENDER / PRODUCTION:
# AWS_PROFILE will normally NOT exist.
# Boto3 will automatically use:
#
#   AWS_ACCESS_KEY_ID
#   AWS_SECRET_ACCESS_KEY
#   AWS_SESSION_TOKEN (if present)
#
# from environment variables.
#
# ============================================================

if AWS_PROFILE:
    session_kwargs["profile_name"] = AWS_PROFILE


# Create AWS session
session = boto3.Session(**session_kwargs)


# ============================================================
# AWS CLIENTS
# ============================================================

ec2 = session.client("ec2")

cloudwatch = session.client("cloudwatch")

cloudtrail = session.client("cloudtrail")

# Cost Explorer is only available through us-east-1
ce = session.client(
    "ce",
    region_name="us-east-1"
)


# ============================================================
# TOOL 1 — LIST EC2 INSTANCES
# ============================================================

@mcp.tool()
def list_ec2_instances() -> list[dict]:
    """List all EC2 instances in the AWS account."""

    try:

        response = ec2.describe_instances()

        instances = []

        for reservation in response["Reservations"]:

            for instance in reservation["Instances"]:

                instances.append({
                    "instance_id": instance["InstanceId"],

                    "state": instance["State"]["Name"],

                    "instance_type": instance["InstanceType"],

                    "private_ip": instance.get(
                        "PrivateIpAddress",
                        "N/A"
                    ),

                    "public_ip": instance.get(
                        "PublicIpAddress",
                        "N/A"
                    )
                })

        return instances

    except Exception as error:

        return [
            {
                "error": str(error)
            }
        ]


# ============================================================
# TOOL 2 — CLOUDWATCH CPU METRICS
# ============================================================

@mcp.tool()
def get_cloudwatch_metrics(
    instance_id: str,
    hours: int = 1
) -> dict:
    """Get EC2 CPU utilization from CloudWatch."""

    try:

        end_time = datetime.now(timezone.utc)

        start_time = (
            end_time -
            timedelta(hours=hours)
        )

        response = cloudwatch.get_metric_statistics(

            Namespace="AWS/EC2",

            MetricName="CPUUtilization",

            Dimensions=[
                {
                    "Name": "InstanceId",
                    "Value": instance_id
                }
            ],

            StartTime=start_time,

            EndTime=end_time,

            Period=300,

            Statistics=[
                "Average",
                "Maximum"
            ]
        )

        datapoints = []

        for point in response.get(
            "Datapoints",
            []
        ):

            datapoints.append({

                "timestamp": point[
                    "Timestamp"
                ].isoformat(),

                "average_cpu": round(
                    point.get(
                        "Average",
                        0
                    ),
                    2
                ),

                "maximum_cpu": round(
                    point.get(
                        "Maximum",
                        0
                    ),
                    2
                )
            })

        datapoints.sort(
            key=lambda x: x["timestamp"],
            reverse=True
        )

        return {

            "instance_id": instance_id,

            "metric": "CPUUtilization",

            "period_hours": hours,

            "datapoints": datapoints
        }

    except Exception as error:

        return {

            "instance_id": instance_id,

            "error": str(error)
        }


# ============================================================
# TOOL 3 — CLOUDWATCH ALARMS
# ============================================================

@mcp.tool()
def get_cloudwatch_alarms() -> dict:
    """Get CloudWatch metric and composite alarms."""

    try:

        response = cloudwatch.describe_alarms()

        metric_alarms = []

        for alarm in response.get(
            "MetricAlarms",
            []
        ):

            metric_alarms.append({

                "alarm_name": alarm[
                    "AlarmName"
                ],

                "state": alarm[
                    "StateValue"
                ],

                "reason": alarm.get(
                    "StateReason",
                    "N/A"
                ),

                "metric": alarm.get(
                    "MetricName",
                    "N/A"
                ),

                "namespace": alarm.get(
                    "Namespace",
                    "N/A"
                )
            })

        composite_alarms = []

        for alarm in response.get(
            "CompositeAlarms",
            []
        ):

            composite_alarms.append({

                "alarm_name": alarm[
                    "AlarmName"
                ],

                "state": alarm[
                    "StateValue"
                ],

                "reason": alarm.get(
                    "StateReason",
                    "N/A"
                )
            })

        return {

            "metric_alarms": metric_alarms,

            "composite_alarms": composite_alarms
        }

    except Exception as error:

        return {
            "error": str(error)
        }


# ============================================================
# TOOL 4 — CLOUDTRAIL EVENTS
# ============================================================

@mcp.tool()
def get_cloudtrail_events(
    hours: int = 1,
    max_events: int = 20
) -> dict:
    """Get recent AWS API activity from CloudTrail."""

    try:

        hours = max(
            1,
            min(hours, 24)
        )

        max_events = max(
            1,
            min(max_events, 50)
        )

        end_time = datetime.now(
            timezone.utc
        )

        start_time = (
            end_time -
            timedelta(hours=hours)
        )

        response = cloudtrail.lookup_events(

            StartTime=start_time,

            EndTime=end_time,

            MaxResults=max_events
        )

        events = []

        for event in response.get(
            "Events",
            []
        ):

            events.append({

                "event_id": event.get(
                    "EventId",
                    "N/A"
                ),

                "event_name": event.get(
                    "EventName",
                    "N/A"
                ),

                "event_source": event.get(
                    "EventSource",
                    "N/A"
                ),

                "username": event.get(
                    "Username",
                    "N/A"
                ),

                "event_time": (
                    event["EventTime"].isoformat()
                    if event.get("EventTime")
                    else "N/A"
                ),

                "resources": event.get(
                    "Resources",
                    []
                )
            })

        return {

            "lookback_hours": hours,

            "event_count": len(events),

            "events": events
        }

    except Exception as error:

        return {
            "error": str(error)
        }


# ============================================================
# TOOL 5 — AWS HEALTH SUMMARY
# ============================================================

@mcp.tool()
def get_aws_health_summary() -> dict:
    """
    Get a consolidated operational health summary
    of the AWS environment.

    Includes:
    - EC2 instance states
    - CloudWatch alarms
    - Recent CloudTrail activity
    """

    try:

        # ----------------------------------------------------
        # 1. EC2 INSTANCES
        # ----------------------------------------------------

        ec2_response = ec2.describe_instances()

        instances = []

        for reservation in ec2_response[
            "Reservations"
        ]:

            for instance in reservation[
                "Instances"
            ]:

                instances.append({

                    "instance_id": instance[
                        "InstanceId"
                    ],

                    "state": instance[
                        "State"
                    ]["Name"],

                    "instance_type": instance[
                        "InstanceType"
                    ],

                    "private_ip": instance.get(
                        "PrivateIpAddress",
                        "N/A"
                    ),

                    "public_ip": instance.get(
                        "PublicIpAddress",
                        "N/A"
                    )
                })

        # ----------------------------------------------------
        # 2. CLOUDWATCH ALARMS
        # ----------------------------------------------------

        alarm_response = cloudwatch.describe_alarms()

        alarms = []

        for alarm in alarm_response.get(
            "MetricAlarms",
            []
        ):

            alarms.append({

                "alarm_name": alarm[
                    "AlarmName"
                ],

                "state": alarm[
                    "StateValue"
                ],

                "reason": alarm.get(
                    "StateReason",
                    "N/A"
                )
            })

        # ----------------------------------------------------
        # 3. CLOUDTRAIL EVENTS
        # ----------------------------------------------------

        end_time = datetime.now(
            timezone.utc
        )

        start_time = (
            end_time -
            timedelta(hours=1)
        )

        cloudtrail_response = (
            cloudtrail.lookup_events(

                StartTime=start_time,

                EndTime=end_time,

                MaxResults=20
            )
        )

        events = []

        for event in cloudtrail_response.get(
            "Events",
            []
        ):

            events.append({

                "event_name": event.get(
                    "EventName",
                    "N/A"
                ),

                "event_source": event.get(
                    "EventSource",
                    "N/A"
                ),

                "username": event.get(
                    "Username",
                    "N/A"
                ),

                "event_time": (
                    event["EventTime"].isoformat()
                    if event.get("EventTime")
                    else "N/A"
                )
            })

        # ----------------------------------------------------
        # 4. BASIC HEALTH COUNTS
        # ----------------------------------------------------

        running_instances = sum(

            1

            for instance in instances

            if instance["state"] == "running"
        )

        stopped_instances = sum(

            1

            for instance in instances

            if instance["state"] == "stopped"
        )

        alarm_count = len(alarms)

        active_alarms = sum(

            1

            for alarm in alarms

            if alarm["state"] == "ALARM"
        )

        # ----------------------------------------------------
        # 5. FINAL SUMMARY
        # ----------------------------------------------------

        return {

            "region": AWS_REGION,

            "ec2": {

                "total_instances": len(
                    instances
                ),

                "running": running_instances,

                "stopped": stopped_instances,

                "instances": instances
            },

            "cloudwatch": {

                "total_alarms": alarm_count,

                "active_alarms": active_alarms,

                "alarms": alarms
            },

            "cloudtrail": {

                "lookback_hours": 1,

                "event_count": len(events),

                "recent_events": events
            },

            "overall_status": (

                "ALERT"

                if active_alarms > 0

                else "HEALTHY"
            )
        }

    except Exception as error:

        return {

            "overall_status": "ERROR",

            "error": str(error)
        }


# ============================================================
# TOOL 6 — AWS COST SUMMARY
# ============================================================

@mcp.tool()
def get_aws_cost_summary(
    days: int = 7
) -> dict:
    """
    Get AWS cost for the requested number of recent days.

    Includes:
    - Total AWS cost
    - Daily cost
    - Cost grouped by AWS service
    """

    try:

        # Keep the requested period reasonable

        days = max(
            1,
            min(days, 30)
        )

        end_date = datetime.now(
            timezone.utc
        ).date()

        start_date = (
            end_date -
            timedelta(days=days)
        )

        response = ce.get_cost_and_usage(

            TimePeriod={

                "Start": start_date.isoformat(),

                "End": end_date.isoformat()
            },

            Granularity="DAILY",

            Metrics=[
                "UnblendedCost"
            ],

            GroupBy=[
                {
                    "Type": "DIMENSION",
                    "Key": "SERVICE"
                }
            ]
        )

        daily_cost = []

        service_totals = {}

        total_cost = 0.0

        for result in response.get(
            "ResultsByTime",
            []
        ):

            date = result[
                "TimePeriod"
            ]["Start"]

            day_total = 0.0

            for group in result.get(
                "Groups",
                []
            ):

                service_name = group[
                    "Keys"
                ][0]

                amount = float(

                    group[
                        "Metrics"
                    ][
                        "UnblendedCost"
                    ][
                        "Amount"
                    ]
                )

                day_total += amount

                service_totals[
                    service_name
                ] = (

                    service_totals.get(
                        service_name,
                        0.0
                    )

                    + amount
                )

            total_cost += day_total

            daily_cost.append({

                "date": date,

                "cost_usd": round(
                    day_total,
                    4
                )
            })

        top_services = sorted(

            [

                {
                    "service": service,

                    "cost_usd": round(
                        cost,
                        4
                    )
                }

                for service, cost
                in service_totals.items()
            ],

            key=lambda x: x[
                "cost_usd"
            ],

            reverse=True
        )

        return {

            "period_days": days,

            "start_date": (
                start_date.isoformat()
            ),

            "end_date": (
                end_date.isoformat()
            ),

            "currency": "USD",

            "total_cost_usd": round(
                total_cost,
                4
            ),

            "daily_cost": daily_cost,

            "top_services": top_services[
                :10
            ]
        }

    except Exception as error:

        return {
            "error": str(error)
        }


# ============================================================
# START MCP SERVER
# ============================================================

if __name__ == "__main__":

    mcp.run(
        transport="stdio"
    )