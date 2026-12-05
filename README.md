# Geospatial Data Analysis - Store Expansion

**Goal:** Find regions with high demand but low store presence.

**Method:** Mapped sales by city (bubble size = sales). Calculated sales per store to measure how underserved each city is. Ranked cities and picked the top 3.

**Files**
- `geospatial_analysis.py` - full analysis code
- `sales_data.csv` - sample sales data
- `top3_expansion.csv` - recommended locations
- `expansion_map.png` - map output

**Key insights**
- Cities with high sales but few stores show the strongest unmet demand.
- Texas and the Southeast have large sales with very few stores.
- The top 3 recommended locations are shown circled in blue on the map.
- Next step: validate with rent costs and competitor locations.

Run: `pip install pandas matplotlib` then `python geospatial_analysis.py`
