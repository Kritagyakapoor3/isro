import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta


records = []


sites = [
    "DELHI_HUB",
    "MUMBAI_BRANCH",
    "PUNE_BRANCH",
    "BANGALORE_BRANCH",
    "NOIDA_DATACENTER"
]


fault_types = [
    "NORMAL",
    "MPLS_CONGESTION",
    "BGP_FLAPPING",
    "TUNNEL_FAILURE",
    "QOS_FAILURE",
    "ROUTER_OVERLOAD"
]


start_time = datetime(2026,1,1,0,0)


for i in range(50000):

    timestamp = start_time + timedelta(minutes=i)

    site = random.choice(sites)

    device = "CE_" + site


    fault = random.choices(
        fault_types,
        weights=[70,10,5,5,5,5]
    )[0]


    # Healthy values

    bandwidth = np.random.randint(20,60)
    latency = np.random.randint(10,40)
    jitter = np.random.randint(1,8)
    packet_loss = round(
        np.random.uniform(0,1),
        2
    )

    cpu = np.random.randint(20,60)

    memory = np.random.randint(30,70)

    bgp_state = 1

    bgp_flaps = 0

    ospf_neighbors = 3

    tunnel_health = np.random.randint(
        85,100
    )

    qos_drops = np.random.randint(
        0,100
    )

    risk = np.random.randint(
        0,30
    )

    failure_minutes = 0



    # MPLS congestion

    if fault=="MPLS_CONGESTION":

        bandwidth=np.random.randint(80,100)
        latency=np.random.randint(80,150)
        jitter=np.random.randint(20,50)

        packet_loss=round(
            np.random.uniform(3,10),
            2
        )

        risk=np.random.randint(70,100)

        failure_minutes=np.random.randint(5,30)



    # BGP problem

    elif fault=="BGP_FLAPPING":

        bgp_state=random.choice([0,1])

        bgp_flaps=np.random.randint(
            8,25
        )

        latency=np.random.randint(
            50,120
        )

        risk=np.random.randint(
            70,95
        )

        failure_minutes=np.random.randint(
            5,20
        )



    # Tunnel issue

    elif fault=="TUNNEL_FAILURE":

        tunnel_health=np.random.randint(
            10,50
        )

        jitter=np.random.randint(
            30,70
        )

        packet_loss=round(
            np.random.uniform(5,15),
            2
        )

        risk=np.random.randint(
            75,100
        )

        failure_minutes=np.random.randint(
            5,25
        )



    # QoS issue

    elif fault=="QOS_FAILURE":

        qos_drops=np.random.randint(
            1000,5000
        )

        latency=np.random.randint(
            70,150
        )

        risk=np.random.randint(
            70,95
        )

        failure_minutes=np.random.randint(
            10,30
        )



    # Router overload

    elif fault=="ROUTER_OVERLOAD":

        cpu=np.random.randint(
            85,100
        )

        memory=np.random.randint(
            85,100
        )

        risk=np.random.randint(
            75,100
        )

        failure_minutes=np.random.randint(
            5,20
        )


    records.append([

        timestamp,
        site,
        device,
        "Gig0/1",

        bandwidth,
        latency,
        jitter,
        packet_loss,

        cpu,
        memory,

        bgp_state,
        bgp_flaps,
        ospf_neighbors,

        tunnel_health,
        qos_drops,

        risk,
        fault,
        failure_minutes

    ])



columns=[

"timestamp",
"site_id",
"device_id",
"interface",

"bandwidth_usage_percent",
"latency_ms",
"jitter_ms",
"packet_loss_percent",

"cpu_usage_percent",
"memory_usage_percent",

"bgp_state",
"bgp_flap_count",
"ospf_neighbor_count",

"tunnel_health_score",
"qos_drop_count",

"risk_score",
"failure_type",
"failure_in_minutes"

]


df=pd.DataFrame(
    records,
    columns=columns
)


df.to_csv("network_telemetry.csv", index=False)


print(
    "Dataset Generated Successfully"
)

print(df.shape)