import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import pulp
import networkx as nx


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Supply Chain Network Optimization",
    page_icon="🚚",
    layout="wide"
)


# ============================================================
# TITLE
# ============================================================

st.title("🚚 Supply Chain Network Optimization")

st.markdown(
    """
    ### Factories → Warehouses → Customers

    This application determines the optimal supply-chain network by
    simultaneously deciding:

    - Which warehouses should be opened
    - How much each factory should produce
    - How much to ship from factories to warehouses
    - How much each warehouse should ship to customers
    - How to satisfy all customer demand at minimum total cost

    **Core principle:** Local optimization does not necessarily produce
    global supply-chain optimization.
    """
)


# ============================================================
# SIDEBAR
# ============================================================

st.sidebar.header("⚙️ Network Configuration")


# ============================================================
# FACTORY INPUTS
# ============================================================

st.sidebar.subheader("🏭 Factory Parameters")

f1_capacity = st.sidebar.number_input(
    "F1 Capacity",
    min_value=0,
    value=6000,
    step=500
)

f2_capacity = st.sidebar.number_input(
    "F2 Capacity",
    min_value=0,
    value=5000,
    step=500
)

f1_production_cost = st.sidebar.number_input(
    "F1 Production Cost",
    min_value=0.0,
    value=8.0,
    step=0.5
)

f2_production_cost = st.sidebar.number_input(
    "F2 Production Cost",
    min_value=0.0,
    value=9.0,
    step=0.5
)


# ============================================================
# WAREHOUSE INPUTS
# ============================================================

st.sidebar.subheader("🏢 Warehouse Parameters")

w1_capacity = st.sidebar.number_input(
    "W1 Capacity",
    min_value=0,
    value=4000,
    step=500
)

w2_capacity = st.sidebar.number_input(
    "W2 Capacity",
    min_value=0,
    value=5000,
    step=500
)

w3_capacity = st.sidebar.number_input(
    "W3 Capacity",
    min_value=0,
    value=4000,
    step=500
)

w1_fixed = st.sidebar.number_input(
    "W1 Fixed Opening Cost",
    min_value=0.0,
    value=12000.0,
    step=1000.0
)

w2_fixed = st.sidebar.number_input(
    "W2 Fixed Opening Cost",
    min_value=0.0,
    value=15000.0,
    step=1000.0
)

w3_fixed = st.sidebar.number_input(
    "W3 Fixed Opening Cost",
    min_value=0.0,
    value=10000.0,
    step=1000.0
)


# ============================================================
# CUSTOMER DEMAND
# ============================================================

st.sidebar.subheader("🛒 Customer Demand")

c1_demand = st.sidebar.number_input(
    "C1 Demand",
    min_value=0,
    value=2000,
    step=500
)

c2_demand = st.sidebar.number_input(
    "C2 Demand",
    min_value=0,
    value=2500,
    step=500
)

c3_demand = st.sidebar.number_input(
    "C3 Demand",
    min_value=0,
    value=1500,
    step=500
)

c4_demand = st.sidebar.number_input(
    "C4 Demand",
    min_value=0,
    value=2000,
    step=500
)


# ============================================================
# FACTORY → WAREHOUSE COSTS
# ============================================================

st.sidebar.subheader("🚛 Factory → Warehouse Costs")

fw_costs = {}

fw_costs[("F1", "W1")] = st.sidebar.number_input(
    "F1 → W1",
    min_value=0.0,
    value=2.0,
    step=0.5
)

fw_costs[("F1", "W2")] = st.sidebar.number_input(
    "F1 → W2",
    min_value=0.0,
    value=3.0,
    step=0.5
)

fw_costs[("F1", "W3")] = st.sidebar.number_input(
    "F1 → W3",
    min_value=0.0,
    value=4.0,
    step=0.5
)

fw_costs[("F2", "W1")] = st.sidebar.number_input(
    "F2 → W1",
    min_value=0.0,
    value=3.0,
    step=0.5
)

fw_costs[("F2", "W2")] = st.sidebar.number_input(
    "F2 → W2",
    min_value=0.0,
    value=2.0,
    step=0.5
)

fw_costs[("F2", "W3")] = st.sidebar.number_input(
    "F2 → W3",
    min_value=0.0,
    value=3.0,
    step=0.5
)


# ============================================================
# WAREHOUSE → CUSTOMER COSTS
# ============================================================

st.sidebar.subheader("📦 Warehouse → Customer Costs")

wc_costs = {}

for w in ["W1", "W2", "W3"]:

    for c in ["C1", "C2", "C3", "C4"]:

        default_values = {
            ("W1", "C1"): 2,
            ("W1", "C2"): 3,
            ("W1", "C3"): 4,
            ("W1", "C4"): 5,

            ("W2", "C1"): 4,
            ("W2", "C2"): 2,
            ("W2", "C3"): 3,
            ("W2", "C4"): 2,

            ("W3", "C1"): 3,
            ("W3", "C2"): 4,
            ("W3", "C3"): 2,
            ("W3", "C4"): 3
        }

        wc_costs[(w, c)] = st.sidebar.number_input(
            f"{w} → {c}",
            min_value=0.0,
            value=float(default_values[(w, c)]),
            step=0.5
        )


# ============================================================
# OPTIONAL HANDLING COST
# ============================================================

st.sidebar.subheader("📦 Warehouse Handling")

include_handling = st.sidebar.checkbox(
    "Include warehouse handling costs",
    value=True
)

handling_cost = {}

handling_cost["W1"] = st.sidebar.number_input(
    "W1 Handling Cost",
    min_value=0.0,
    value=1.20,
    step=0.10
)

handling_cost["W2"] = st.sidebar.number_input(
    "W2 Handling Cost",
    min_value=0.0,
    value=1.50,
    step=0.10
)

handling_cost["W3"] = st.sidebar.number_input(
    "W3 Handling Cost",
    min_value=0.0,
    value=1.00,
    step=0.10
)


# ============================================================
# DATA DICTIONARIES
# ============================================================

factories = ["F1", "F2"]
warehouses = ["W1", "W2", "W3"]
customers = ["C1", "C2", "C3", "C4"]

factory_capacity = {
    "F1": f1_capacity,
    "F2": f2_capacity
}

production_cost = {
    "F1": f1_production_cost,
    "F2": f2_production_cost
}

warehouse_capacity = {
    "W1": w1_capacity,
    "W2": w2_capacity,
    "W3": w3_capacity
}

warehouse_fixed_cost = {
    "W1": w1_fixed,
    "W2": w2_fixed,
    "W3": w3_fixed
}

customer_demand = {
    "C1": c1_demand,
    "C2": c2_demand,
    "C3": c3_demand,
    "C4": c4_demand
}


# ============================================================
# TOTAL DEMAND
# ============================================================

total_demand = sum(customer_demand.values())

total_factory_capacity = sum(
    factory_capacity.values()
)

total_warehouse_capacity = sum(
    warehouse_capacity.values()
)


# ============================================================
# FEASIBILITY CHECK
# ============================================================

if total_factory_capacity < total_demand:

    st.error(
        f"⚠️ Infeasible network: total factory capacity "
        f"({total_factory_capacity:,}) is less than total demand "
        f"({total_demand:,})."
    )

    st.stop()


if total_warehouse_capacity < total_demand:

    st.error(
        f"⚠️ Infeasible network: total warehouse capacity "
        f"({total_warehouse_capacity:,}) is less than total demand "
        f"({total_demand:,})."
    )

    st.stop()


# ============================================================
# OPTIMIZATION FUNCTION
# ============================================================

def optimize_network():

    model = pulp.LpProblem(
        "Supply_Chain_Network",
        pulp.LpMinimize
    )

    # --------------------------------------------------------
    # Decision variables
    # --------------------------------------------------------

    open_wh = pulp.LpVariable.dicts(
        "Open",
        warehouses,
        cat="Binary"
    )

    fw_flow = pulp.LpVariable.dicts(
        "FW",
        [(i, j) for i in factories for j in warehouses],
        lowBound=0,
        cat="Continuous"
    )

    wc_flow = pulp.LpVariable.dicts(
        "WC",
        [(j, k) for j in warehouses for k in customers],
        lowBound=0,
        cat="Continuous"
    )

    # --------------------------------------------------------
    # Cost components
    # --------------------------------------------------------

    production_total = pulp.lpSum(
        production_cost[i] *
        fw_flow[(i, j)]
        for i in factories
        for j in warehouses
    )

    fw_transport_total = pulp.lpSum(
        fw_costs[(i, j)] *
        fw_flow[(i, j)]
        for i in factories
        for j in warehouses
    )

    wc_transport_total = pulp.lpSum(
        wc_costs[(j, k)] *
        wc_flow[(j, k)]
        for j in warehouses
        for k in customers
    )

    fixed_total = pulp.lpSum(
        warehouse_fixed_cost[j] *
        open_wh[j]
        for j in warehouses
    )

    if include_handling:

        handling_total = pulp.lpSum(
            handling_cost[j] *
            wc_flow[(j, k)]
            for j in warehouses
            for k in customers
        )

    else:

        handling_total = 0

    # --------------------------------------------------------
    # Objective
    # --------------------------------------------------------

    model += (
        production_total
        + fw_transport_total
        + wc_transport_total
        + fixed_total
        + handling_total
    )

    # --------------------------------------------------------
    # Factory capacity
    # --------------------------------------------------------

    for i in factories:

        model += (
            pulp.lpSum(
                fw_flow[(i, j)]
                for j in warehouses
            )
            <= factory_capacity[i]
        )

    # --------------------------------------------------------
    # Warehouse capacity
    # --------------------------------------------------------

    for j in warehouses:

        model += (
            pulp.lpSum(
                wc_flow[(j, k)]
                for k in customers
            )
            <=
            warehouse_capacity[j] * open_wh[j]
        )

    # --------------------------------------------------------
    # Warehouse flow balance
    # --------------------------------------------------------

    for j in warehouses:

        model += (
            pulp.lpSum(
                fw_flow[(i, j)]
                for i in factories
            )
            ==
            pulp.lpSum(
                wc_flow[(j, k)]
                for k in customers
            )
        )

    # --------------------------------------------------------
    # Customer demand
    # --------------------------------------------------------

    for k in customers:

        model += (
            pulp.lpSum(
                wc_flow[(j, k)]
                for j in warehouses
            )
            ==
            customer_demand[k]
        )

    # --------------------------------------------------------
    # Solve
    # --------------------------------------------------------

    model.solve(
        pulp.PULP_CBC_CMD(msg=False)
    )

    return (
        model,
        open_wh,
        fw_flow,
        wc_flow,
        production_total,
        fw_transport_total,
        wc_transport_total,
        fixed_total,
        handling_total
    )


# ============================================================
# RUN OPTIMIZATION
# ============================================================

results = optimize_network()

(
    model,
    open_wh,
    fw_flow,
    wc_flow,
    production_total,
    fw_transport_total,
    wc_transport_total,
    fixed_total,
    handling_total
) = results


if pulp.LpStatus[model.status] != "Optimal":

    st.error(
        "The optimization model could not find an optimal solution."
    )

    st.stop()


# ============================================================
# RESULTS
# ============================================================

total_cost = pulp.value(model.objective)

production_value = pulp.value(production_total)

fw_transport_value = pulp.value(
    fw_transport_total
)

wc_transport_value = pulp.value(
    wc_transport_total
)

fixed_value = pulp.value(
    fixed_total
)

handling_value = pulp.value(
    handling_total
)


# ============================================================
# KPI DASHBOARD
# ============================================================

st.header("📊 Optimization Dashboard")

open_count = sum(
    1
    for j in warehouses
    if pulp.value(open_wh[j]) > 0.5
)

total_production = sum(
    pulp.value(fw_flow[(i, j)])
    for i in factories
    for j in warehouses
)

average_cost = (
    total_cost / total_demand
    if total_demand > 0
    else 0
)

factory_utilization = (
    total_production /
    total_factory_capacity *
    100
    if total_factory_capacity > 0
    else 0
)


col1, col2, col3, col4, col5 = st.columns(5)

col1.metric(
    "💰 Total Cost",
    f"${total_cost:,.0f}"
)

col2.metric(
    "📦 Demand",
    f"{total_demand:,.0f}"
)

col3.metric(
    "🏭 Production",
    f"{total_production:,.0f}"
)

col4.metric(
    "🏢 Warehouses Open",
    f"{open_count} / 3"
)

col5.metric(
    "💵 Cost / Unit",
    f"${average_cost:,.2f}"
)


st.divider()


# ============================================================
# WAREHOUSE DECISION
# ============================================================

st.subheader("🏢 Optimal Warehouse Decisions")

warehouse_status = []

for j in warehouses:

    opened = (
        pulp.value(open_wh[j]) > 0.5
    )

    throughput = sum(
        pulp.value(
            wc_flow[(j, k)]
        )
        for k in customers
    )

    utilization = (
        throughput /
        warehouse_capacity[j] *
        100
        if warehouse_capacity[j] > 0
        else 0
    )

    warehouse_status.append({

        "Warehouse": j,

        "Status":
            "OPEN" if opened else "CLOSED",

        "Capacity":
            warehouse_capacity[j],

        "Throughput":
            round(throughput, 2),

        "Utilization (%)":
            round(utilization, 2),

        "Fixed Cost":
            warehouse_fixed_cost[j]

    })


warehouse_df = pd.DataFrame(
    warehouse_status
)

st.dataframe(
    warehouse_df,
    use_container_width=True,
    hide_index=True
)


# ============================================================
# NETWORK GRAPH
# ============================================================

st.subheader("🗺️ Optimal Supply Chain Network")

G = nx.DiGraph()

# Add nodes
for f in factories:
    G.add_node(f, type="factory")

for w in warehouses:
    if pulp.value(open_wh[w]) > 0.5:
        G.add_node(w, type="warehouse")

for c in customers:
    G.add_node(c, type="customer")


# Add factory → warehouse edges
for i in factories:

    for j in warehouses:

        quantity = pulp.value(
            fw_flow[(i, j)]
        )

        if quantity > 0.001:

            G.add_edge(
                i,
                j,
                weight=quantity
            )


# Add warehouse → customer edges
for j in warehouses:

    if pulp.value(open_wh[j]) > 0.5:

        for k in customers:

            quantity = pulp.value(
                wc_flow[(j, k)]
            )

            if quantity > 0.001:

                G.add_edge(
                    j,
                    k,
                    weight=quantity
                )


fig, ax = plt.subplots(
    figsize=(16, 9)
)

positions = {}

positions["F1"] = (0, 2)
positions["F2"] = (0, 0)

positions["W1"] = (4, 3)
positions["W2"] = (4, 1)
positions["W3"] = (4, -1)

positions["C1"] = (8, 3)
positions["C2"] = (8, 1)
positions["C3"] = (8, -1)
positions["C4"] = (8, -3)


# Draw nodes
nx.draw_networkx_nodes(
    G,
    positions,
    node_size=2500,
    ax=ax
)

# Draw edges
edges = G.edges()

nx.draw_networkx_edges(
    G,
    positions,
    arrows=True,
    arrowsize=20,
    width=2,
    ax=ax
)

# Labels
nx.draw_networkx_labels(
    G,
    positions,
    font_size=12,
    font_weight="bold",
    ax=ax
)


# Edge labels
edge_labels = {
    (u, v): f"{G[u][v]['weight']:,.0f}"
    for u, v in G.edges()
}

nx.draw_networkx_edge_labels(
    G,
    positions,
    edge_labels=edge_labels,
    font_size=9,
    ax=ax
)

ax.set_title(
    "Optimal Factory → Warehouse → Customer Network",
    fontsize=16
)

ax.axis("off")

st.pyplot(fig)

plt.close(fig)


# ============================================================
# FACTORY PRODUCTION
# ============================================================

st.subheader("🏭 Factory Production")

factory_data = []

for i in factories:

    production = sum(
        pulp.value(
            fw_flow[(i, j)]
        )
        for j in warehouses
    )

    utilization = (
        production /
        factory_capacity[i] *
        100
        if factory_capacity[i] > 0
        else 0
    )

    factory_data.append({

        "Factory": i,

        "Production": production,

        "Capacity":
            factory_capacity[i],

        "Utilization (%)":
            utilization,

        "Production Cost":
            production_cost[i],

        "Production Cost Total":
            production *
            production_cost[i]

    })


factory_df = pd.DataFrame(
    factory_data
)

st.dataframe(
    factory_df.round(2),
    use_container_width=True,
    hide_index=True
)


# ============================================================
# FACTORY PRODUCTION CHART
# ============================================================

fig, ax = plt.subplots(
    figsize=(9, 5)
)

ax.bar(
    factory_df["Factory"],
    factory_df["Production"],
    label="Production"
)

ax.bar(
    factory_df["Factory"],
    factory_df["Capacity"],
    alpha=0.25,
    label="Capacity"
)

ax.set_title(
    "Factory Production vs Capacity"
)

ax.set_ylabel("Units")

ax.legend()

st.pyplot(fig)

plt.close(fig)


# ============================================================
# FACTORY UTILIZATION
# ============================================================

fig, ax = plt.subplots(
    figsize=(9, 5)
)

ax.bar(
    factory_df["Factory"],
    factory_df["Utilization (%)"]
)

ax.axhline(
    100,
    linestyle="--"
)

ax.set_title(
    "Factory Capacity Utilization"
)

ax.set_ylabel("Utilization (%)")

st.pyplot(fig)

plt.close(fig)


# ============================================================
# FACTORY → WAREHOUSE MATRIX
# ============================================================

st.subheader(
    "🚛 Factory → Warehouse Shipment Matrix"
)

fw_matrix = pd.DataFrame(
    index=factories,
    columns=warehouses
)

for i in factories:

    for j in warehouses:

        fw_matrix.loc[i, j] = round(
            pulp.value(
                fw_flow[(i, j)]
            ),
            2
        )

fw_matrix = fw_matrix.astype(float)

st.dataframe(
    fw_matrix.style.format("{:,.0f}"),
    use_container_width=True
)


# Heatmap
fig, ax = plt.subplots(
    figsize=(9, 5)
)

im = ax.imshow(
    fw_matrix.values
)

ax.set_xticks(
    range(len(warehouses))
)

ax.set_xticklabels(
    warehouses
)

ax.set_yticks(
    range(len(factories))
)

ax.set_yticklabels(
    factories
)

ax.set_title(
    "Factory → Warehouse Shipment Heatmap"
)

for x in range(
    len(factories)
):

    for y in range(
        len(warehouses)
    ):

        ax.text(
            y,
            x,
            f"{fw_matrix.iloc[x, y]:,.0f}",
            ha="center",
            va="center"
        )

plt.colorbar(
    im,
    ax=ax,
    label="Units"
)

st.pyplot(fig)

plt.close(fig)


# ============================================================
# WAREHOUSE THROUGHPUT
# ============================================================

warehouse_throughput = []

for j in warehouses:

    throughput = sum(
        pulp.value(
            wc_flow[(j, k)]
        )
        for k in customers
    )

    warehouse_throughput.append({

        "Warehouse": j,

        "Throughput": throughput,

        "Capacity":
            warehouse_capacity[j],

        "Utilization (%)":
            throughput /
            warehouse_capacity[j] *
            100
            if warehouse_capacity[j] > 0
            else 0

    })


warehouse_throughput_df = pd.DataFrame(
    warehouse_throughput
)


st.subheader("📦 Warehouse Throughput")

st.dataframe(
    warehouse_throughput_df.round(2),
    use_container_width=True,
    hide_index=True
)


# ============================================================
# WAREHOUSE THROUGHPUT CHART
# ============================================================

fig, ax = plt.subplots(
    figsize=(9, 5)
)

ax.bar(
    warehouse_throughput_df["Warehouse"],
    warehouse_throughput_df["Throughput"],
    label="Throughput"
)

ax.bar(
    warehouse_throughput_df["Warehouse"],
    warehouse_throughput_df["Capacity"],
    alpha=0.25,
    label="Capacity"
)

ax.set_title(
    "Warehouse Throughput vs Capacity"
)

ax.set_ylabel("Units")

ax.legend()

st.pyplot(fig)

plt.close(fig)


# ============================================================
# WAREHOUSE UTILIZATION
# ============================================================

fig, ax = plt.subplots(
    figsize=(9, 5)
)

ax.bar(
    warehouse_throughput_df["Warehouse"],
    warehouse_throughput_df["Utilization (%)"]
)

ax.axhline(
    100,
    linestyle="--"
)

ax.set_title(
    "Warehouse Capacity Utilization"
)

ax.set_ylabel(
    "Utilization (%)"
)

st.pyplot(fig)

plt.close(fig)


# ============================================================
# WAREHOUSE → CUSTOMER MATRIX
# ============================================================

st.subheader(
    "📦 Warehouse → Customer Shipment Matrix"
)

wc_matrix = pd.DataFrame(
    index=warehouses,
    columns=customers
)

for j in warehouses:

    for k in customers:

        wc_matrix.loc[j, k] = round(
            pulp.value(
                wc_flow[(j, k)]
            ),
            2
        )

wc_matrix = wc_matrix.astype(float)

st.dataframe(
    wc_matrix.style.format("{:,.0f}"),
    use_container_width=True
)


# ============================================================
# WAREHOUSE → CUSTOMER HEATMAP
# ============================================================

fig, ax = plt.subplots(
    figsize=(10, 6)
)

im = ax.imshow(
    wc_matrix.values
)

ax.set_xticks(
    range(len(customers))
)

ax.set_xticklabels(
    customers
)

ax.set_yticks(
    range(len(warehouses))
)

ax.set_yticklabels(
    warehouses
)

ax.set_title(
    "Warehouse → Customer Shipment Heatmap"
)

for x in range(
    len(warehouses)
):

    for y in range(
        len(customers)
    ):

        ax.text(
            y,
            x,
            f"{wc_matrix.iloc[x, y]:,.0f}",
            ha="center",
            va="center"
        )

plt.colorbar(
    im,
    ax=ax,
    label="Units"
)

st.pyplot(fig)

plt.close(fig)


# ============================================================
# CUSTOMER DEMAND VS SUPPLY
# ============================================================

customer_data = []

for k in customers:

    supplied = sum(
        pulp.value(
            wc_flow[(j, k)]
        )
        for j in warehouses
    )

    customer_data.append({

        "Customer": k,

        "Demand":
            customer_demand[k],

        "Supply":
            supplied,

        "Difference":
            supplied -
            customer_demand[k]

    })


customer_df = pd.DataFrame(
    customer_data
)


st.subheader(
    "🛒 Customer Demand vs Supply"
)

st.dataframe(
    customer_df.round(2),
    use_container_width=True,
    hide_index=True
)


fig, ax = plt.subplots(
    figsize=(10, 5)
)

x = np.arange(
    len(customers)
)

width = 0.35

ax.bar(
    x - width / 2,
    customer_df["Demand"],
    width,
    label="Demand"
)

ax.bar(
    x + width / 2,
    customer_df["Supply"],
    width,
    label="Supply"
)

ax.set_xticks(x)

ax.set_xticklabels(customers)

ax.set_ylabel("Units")

ax.set_title(
    "Customer Demand vs Allocated Supply"
)

ax.legend()

st.pyplot(fig)

plt.close(fig)


# ============================================================
# CUSTOMER ALLOCATION STACKED BAR
# ============================================================

allocation_df = wc_matrix.T

fig, ax = plt.subplots(
    figsize=(11, 6)
)

bottom = np.zeros(
    len(customers)
)

for warehouse in warehouses:

    values = allocation_df[
        warehouse
    ].values

    ax.bar(
        customers,
        values,
        bottom=bottom,
        label=warehouse
    )

    bottom += values


ax.set_title(
    "Customer Supply Allocation by Warehouse"
)

ax.set_ylabel("Units")

ax.legend(
    title="Warehouse"
)

st.pyplot(fig)

plt.close(fig)


# ============================================================
# COST BREAKDOWN
# ============================================================

st.subheader("💰 Supply Chain Cost Breakdown")

cost_df = pd.DataFrame({

    "Cost Component": [

        "Production",
        "Factory → Warehouse",
        "Warehouse → Customer",
        "Warehouse Fixed",
        "Warehouse Handling"

    ],

    "Cost": [

        production_value,
        fw_transport_value,
        wc_transport_value,
        fixed_value,
        handling_value

    ]

})


st.dataframe(
    cost_df.style.format(
        {"Cost": "${:,.2f}"}
    ),
    use_container_width=True,
    hide_index=True
)


# ============================================================
# COST PIE CHART
# ============================================================

fig, ax = plt.subplots(
    figsize=(8, 8)
)

ax.pie(
    cost_df["Cost"],
    labels=cost_df["Cost Component"],
    autopct="%1.1f%%",
    startangle=90
)

ax.set_title(
    "Supply Chain Cost Composition"
)

st.pyplot(fig)

plt.close(fig)


# ============================================================
# COST BAR
# ============================================================

fig, ax = plt.subplots(
    figsize=(10, 5)
)

ax.bar(
    cost_df["Cost Component"],
    cost_df["Cost"]
)

ax.set_ylabel("Cost ($)")

ax.set_title(
    "Supply Chain Cost Components"
)

ax.tick_params(
    axis="x",
    rotation=25
)

st.pyplot(fig)

plt.close(fig)


# ============================================================
# PRODUCTION COST BY FACTORY
# ============================================================

fig, ax = plt.subplots(
    figsize=(8, 5)
)

ax.bar(
    factory_df["Factory"],
    factory_df[
        "Production Cost Total"
    ]
)

ax.set_title(
    "Production Cost by Factory"
)

ax.set_ylabel("Cost ($)")

st.pyplot(fig)

plt.close(fig)


# ============================================================
# ROUTE-LEVEL COST
# ============================================================

route_costs = []

for i in factories:

    for j in warehouses:

        quantity = pulp.value(
            fw_flow[(i, j)]
        )

        if quantity > 0:

            route_costs.append({

                "Route":
                    f"{i} → {j}",

                "Units":
                    quantity,

                "Cost per Unit":
                    fw_costs[(i, j)],

                "Total Cost":
                    quantity *
                    fw_costs[(i, j)]

            })


for j in warehouses:

    for k in customers:

        quantity = pulp.value(
            wc_flow[(j, k)]
        )

        if quantity > 0:

            route_costs.append({

                "Route":
                    f"{j} → {k}",

                "Units":
                    quantity,

                "Cost per Unit":
                    wc_costs[(j, k)],

                "Total Cost":
                    quantity *
                    wc_costs[(j, k)]

            })


route_df = pd.DataFrame(
    route_costs
)


st.subheader(
    "🚚 Route-Level Transportation Cost"
)

st.dataframe(
    route_df.round(2),
    use_container_width=True,
    hide_index=True
)


fig, ax = plt.subplots(
    figsize=(12, 6)
)

ax.bar(
    route_df["Route"],
    route_df["Total Cost"]
)

ax.set_title(
    "Transportation Cost by Active Route"
)

ax.set_ylabel("Cost ($)")

ax.tick_params(
    axis="x",
    rotation=45
)

st.pyplot(fig)

plt.close(fig)


# ============================================================
# COST PER UNIT BY CUSTOMER
# ============================================================

customer_cost = []

for k in customers:

    total_customer_cost = 0

    quantity = customer_demand[k]

    for j in warehouses:

        q = pulp.value(
            wc_flow[(j, k)]
        )

        total_customer_cost += (
            q *
            wc_costs[(j, k)]
        )

    customer_cost.append({

        "Customer": k,

        "Demand": quantity,

        "Transportation Cost":
            total_customer_cost,

        "Transportation Cost / Unit":
            total_customer_cost /
            quantity
            if quantity > 0
            else 0

    })


customer_cost_df = pd.DataFrame(
    customer_cost
)


fig, ax = plt.subplots(
    figsize=(9, 5)
)

ax.bar(
    customer_cost_df["Customer"],
    customer_cost_df[
        "Transportation Cost / Unit"
    ]
)

ax.set_title(
    "Average Transportation Cost per Customer Unit"
)

ax.set_ylabel(
    "Cost per Unit ($)"
)

st.pyplot(fig)

plt.close(fig)


# ============================================================
# NETWORK UTILIZATION
# ============================================================

st.subheader(
    "📈 Overall Network Utilization"
)

overall_warehouse_utilization = (
    total_demand /
    total_warehouse_capacity *
    100
)

overall_factory_utilization = (
    total_demand /
    total_factory_capacity *
    100
)

network_util_df = pd.DataFrame({

    "Resource": [
        "Factories",
        "Warehouses"
    ],

    "Utilization (%)": [
        overall_factory_utilization,
        overall_warehouse_utilization
    ]

})


fig, ax = plt.subplots(
    figsize=(8, 5)
)

ax.bar(
    network_util_df["Resource"],
    network_util_df[
        "Utilization (%)"
    ]
)

ax.axhline(
    100,
    linestyle="--"
)

ax.set_title(
    "Overall Network Capacity Utilization"
)

ax.set_ylabel(
    "Utilization (%)"
)

st.pyplot(fig)

plt.close(fig)


# ============================================================
# ROUTE UTILIZATION
# ============================================================

st.subheader(
    "🛣️ Active Route Utilization")

route_util = []

for i in factories:

    for j in warehouses:

        q = pulp.value(
            fw_flow[(i, j)]
        )

        if q > 0:

            route_util.append({

                "Route":
                    f"{i} → {j}",

                "Shipment":
                    q,

                "Unit Cost":
                    fw_costs[(i, j)]

            })


route_util_df = pd.DataFrame(
    route_util
)

if not route_util_df.empty:

    fig, ax = plt.subplots(
        figsize=(10, 5)
    )

    ax.bar(
        route_util_df["Route"],
        route_util_df["Shipment"]
    )

    ax.set_title(
        "Factory → Warehouse Route Volumes"
    )

    ax.set_ylabel("Units")

    st.pyplot(fig)

    plt.close(fig)


# ============================================================
# EXECUTIVE INTERPRETATION
# ============================================================

st.subheader(
    "🧠 Managerial Interpretation"
)


opened = [
    j
    for j in warehouses
    if pulp.value(open_wh[j]) > 0.5
]

closed = [
    j
    for j in warehouses
    if pulp.value(open_wh[j]) <= 0.5
]


st.markdown(
    f"""
    ### Optimal Network

    **Open warehouses:** {", ".join(opened) if opened else "None"}

    **Closed warehouses:** {", ".join(closed) if closed else "None"}

    **Total demand:** {total_demand:,} units

    **Total optimized cost:** ${total_cost:,.2f}

    **Average supply-chain cost:** ${average_cost:,.2f} per unit

    The optimization considers production costs, transportation costs,
    warehouse capacities, warehouse fixed costs, and customer demand
    simultaneously.
    """
)


# ============================================================
# IMPORTANT TEACHING MESSAGE
# ============================================================

st.info(
    """
    💡 **Key Supply Chain Principle**

    The cheapest route for an individual customer is not necessarily
    part of the cheapest overall supply-chain network.

    Factory capacity, warehouse capacity, fixed warehouse costs,
    production costs, and transportation costs interact with each
    other. Therefore, supply-chain decisions should be optimized
    globally rather than locally.
    """
)


# ============================================================
# MODEL FORMULATION
# ============================================================

with st.expander(
    "📐 View Mathematical Model"
):

    st.markdown(
        """
        ### Objective

        Minimize:

        **Production Cost + Factory–Warehouse Transportation Cost
        + Warehouse–Customer Transportation Cost
        + Warehouse Fixed Cost
        + Handling Cost**

        ### Decision Variables

        **yᵢ**

        = 1 if warehouse *i* is opened, otherwise 0.

        **xᵢⱼ**

        = quantity shipped from factory *i* to warehouse *j*.

        **zⱼₖ**

        = quantity shipped from warehouse *j* to customer *k*.

        ### Major Constraints

        **1. Factory capacity**

        Factory shipments cannot exceed factory capacity.

        **2. Warehouse capacity**

        Warehouse shipments cannot exceed capacity when the warehouse
        is open.

        **3. Flow conservation**

        Quantity entering each warehouse must equal quantity leaving it.

        **4. Customer demand**

        Every customer's demand must be completely satisfied.

        **5. Warehouse opening**

        A closed warehouse cannot receive or ship products.
        """
    )


# ============================================================
# DOWNLOAD RESULTS
# ============================================================

st.subheader(
    "📥 Download Optimization Results"
)

result_rows = []

for j in warehouses:

    for k in customers:

        q = pulp.value(
            wc_flow[(j, k)]
        )

        if q > 0:

            result_rows.append({

                "Warehouse":
                    j,

                "Customer":
                    k,

                "Quantity":
                    q,

                "Unit Transportation Cost":
                    wc_costs[(j, k)],

                "Transportation Cost":
                    q *
                    wc_costs[(j, k)]

            })


result_download_df = pd.DataFrame(
    result_rows
)

csv = result_download_df.to_csv(
    index=False
)

st.download_button(
    "⬇️ Download Shipment Plan CSV",
    data=csv,
    file_name="optimal_supply_chain_plan.csv",
    mime="text/csv"
)


# ============================================================
# FOOTER
# ============================================================

st.divider()

st.caption(
    "Supply Chain Network Optimization | "
    "Mixed-Integer Linear Programming using PuLP | "
    "Interactive Streamlit Demonstration"
)