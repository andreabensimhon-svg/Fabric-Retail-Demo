# Demo Script - Retail Fabric Demo

## Duration: 45-60 min

---

## Pre-Demo Checklist

- [ ] Workspace `WS_Retail_Demo` accessible
- [ ] Lakehouse with data loaded
- [ ] Eventstream configured
- [ ] KQL Database with real-time data
- [ ] Agent functional
- [ ] Terminal ready for simulator

---

## 1. Introduction (3 min)

**Talking points:**
- "End-to-end data platform demo"
- "From ingestion to real-time analytics and AI"
- "Multi-site retail scenario with Express and Premium stores"

---

## 2. Data Ingestion (10 min)

### 2.1 Lakehouse

**Open:** `LH_Sales`

**Show:**
- Files/raw/ with source CSVs
- Tables/ with Delta tables

**Key points:**
- "Single storage for files + tables"
- "Open Delta Lake format"

### 2.2 Pipeline

**Open:** `PL_Ingest_Sales`

**Show:**
- Copy activities
- Scheduling options
- Run history

**Key points:**
- "Native Data Factory - no external tool needed"
- "Replaces traditional ETL tools"

---

## 3. Real-Time Intelligence (15 min)

### 3.1 Start Simulator

```bash
python scripts/simulate_realtime.py --mode console --interval 2 --duration 10
```

**Say:** "Simulating point-of-sale transactions in real-time"

### 3.2 Eventstream

**Open:** `ES_Sales_RT`

**Show:**
- Visual flow: Source → Transform → Destination
- Throughput metrics

**Key points:**
- "No code, drag & drop"
- "Can route to multiple destinations"

### 3.3 KQL Queries

**Open:** `KDB_Sales_RT`

**Run these queries:**

```kql
// Last 5 minutes by store
SalesRT
| where event_time > ago(5m)
| summarize revenue = sum(total_amount), txn = count() by store_id
| order by revenue desc
```

```kql
// Live chart
SalesRT
| where event_time > ago(30m)
| summarize revenue = sum(total_amount) by bin(event_time, 1m)
| render timechart
```

**Key points:**
- "See data arriving in real-time"
- "No more waiting for overnight batch"

---

## 4. Fabric Agent (15 min)

**Open:** `AGT_SalesAssistant`

**Ask these questions:**

1. **"What are today's sales?"**
   → Shows basic metrics capability

2. **"How is PS-A6-SOUTH performing?"**
   → Store-specific analysis

3. **"Compare Express vs Premium stores this week"**
   → Comparative analysis

4. **"What are the best sellers?"**
   → Product analysis

5. **"Any anomalies to report?"**
   → Alert detection

**Key points:**
- "Natural language, no SQL needed"
- "Available 24/7, instant answers"
- "Empowers business users"

---

## 5. Summary (5 min)

**Recap:**
1. **Ingestion**: Native Data Factory replaces external ETL
2. **Real-Time**: Seconds instead of D+1
3. **AI Agent**: Self-service analytics for everyone

**Benefits:**
- Single platform
- Time-to-insight reduction
- Data democratization

**Next steps:**
- Identify 2-3 priority use cases
- 2-3 week POC
- Measure ROI

---

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Simulator not working | Check Python installed |
| No data in Eventstream | Check source config |
| Agent wrong answers | Verify Semantic Model connection |
| Slow KQL | Check data retention |
