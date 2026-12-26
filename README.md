The US produced 116 billion cubic feet of natural gas a day in August 2026, the most since these monthly figures begin in 1997 and more than twice as much as in 2005. This dataset has US gas production by month since 1973, by state since 1997, and the gas that was burned off or released.

## What stands out

- **Pennsylvania came from nowhere.** It produced less than 1 billion cubic feet a day in early 2010 and 13 billion five years later. It is now second to Texas, with 21 billion.
- **New Mexico is now third.** It passed Oklahoma in 2022 and Louisiana in 2024, and has quadrupled its output since 2015.
- **Texas is still far ahead**, with 38 billion cubic feet a day, 29% of US output in 2025.
- **The Gulf has faded.** Federal waters produced almost 15 billion cubic feet a day in 1998 and now produce 2 billion.
- **Less gas is wasted than in 2019.** Producers burned off or released 328 billion cubic feet in 2025, 0.7% of what came out of the wells. In 2019 it was 539 billion, or 1.3%.

## Data

- `data/monthly.csv`: one row per month for the whole US.
- `data/by-state.csv`: one row per state and month, for sixteen states and the federal waters in the Gulf.

## Caveats

- **Two measures of production.** Marketed production still holds propane, butane and other liquids. Dry gas is what is left for homes and power stations, about 9% less. State figures are marketed production, so they don't add up to the dry total.
- **Sixteen states, not all.** The EIA groups the small producers as "other states", which we left out.
- **State figures start in 1997.** Until 1996 the EIA counted part of the federal waters with Texas and Louisiana.
- **The newest months are estimates** and get revised.
- **Gas burned or released is published once a year**, so it lags. It relies on what states and companies report.

## Source and licence

US Energy Information Administration, [Natural Gas Gross Withdrawals and Production](https://www.eia.gov/dnav/ng/ng_prod_sum_dc_NUS_mmcf_m.htm), figures to September 2026, retrieved 26 December 2026. [Public domain](https://www.eia.gov/about/copyrights_reuse.php). We put the series side by side and worked out daily rates.

See also [US LNG exports by country](https://datahub.io/core/us-lng-exports-by-country), [US natural gas prices by state](https://datahub.io/core/us-natural-gas-prices-by-state) and [US natural gas storage](https://datahub.io/core/us-natural-gas-storage).

## Upkeep

Updated monthly: the EIA publishes at the end of each month, with figures for two months earlier, and a job fetches and checks them. Figures quoted here and in the chart text are as of September 2026.
