# Provenance

`ng_prod_sum_dc_nus_mmcf_m.xls.gz` (sha256 a4e1411b03b9939ec80e2f90253daf997702aaf66a6e3bb8e38f09d9b60bdce1): the monthly workbook behind the EIA's table "Natural Gas Gross Withdrawals and Production" for the US, https://www.eia.gov/dnav/ng/xls/NG_PROD_SUM_DC_NUS_MMCF_M.xls (gzipped). `ng_prod_sum_a_epg0_vgm_mmcf_m.xls.gz` (sha256 3c1c4fa44a009084cbf0c566c3a950c8baa8f5726389b9da80e7c9872ed6ec98) is the one with marketed production by state, https://www.eia.gov/dnav/ng/xls/NG_PROD_SUM_A_EPG0_VGM_MMCF_M.xls . Retrieved 26 December 2026 with User-Agent `DataHub (+https://datahub.io)`. They are snapshots; the scheduled job updates `data/` only.

Licence (https://www.eia.gov/about/copyrights_reuse.php): US government publications are in the public domain and not subject to copyright protection; the EIA asks to be credited with the date.

Changes made: four of the US series put side by side; state figures started in 1997, because until 1996 the EIA counted part of the federal waters with Texas, Louisiana and Alabama (https://www.eia.gov/dnav/ng/TblDefs/ng_prod_sum_tbldef2.asp); daily rates worked out from the days in each month. No other figure altered.
