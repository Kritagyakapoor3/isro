from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

recommendations = pd.DataFrame({

    "failure_type":[

        "MPLS_CONGESTION",
        "BGP_FLAPPING",
        "TUNNEL_FAILURE",
        "QOS_FAILURE",
        "ROUTER_OVERLOAD"

    ],

    "recommended_action":[

        "Shift traffic to backup SD-WAN tunnel",

        "Restart BGP session and verify peer",

        "Switch to alternate IPSec tunnel",

        "Reapply QoS policy and prioritize voice traffic",

        "Reduce load and monitor CPU utilization"

    ]

})

print(recommendations)

recommendations.to_csv(
    BASE_DIR / "analysis" / "recommendations.csv",
    index=False
)

print("recommendations.csv created successfully!")