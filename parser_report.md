Starting Tally XML Parser...

Analyzing structure of first 10 TALLYMESSAGE elements...

TALLYMESSAGE #1:
  Children: ['UNIT']
  First child 'UNIT' has 11 sub-elements
    Sub-elements: ['NAME', 'GUID', 'ORIGINALNAME', 'ISUPDATINGTARGETID', 'ISDELETED']...

TALLYMESSAGE #2:
  Children: ['UNIT']
  First child 'UNIT' has 11 sub-elements
    Sub-elements: ['NAME', 'GUID', 'ORIGINALNAME', 'ISUPDATINGTARGETID', 'ISDELETED']...

TALLYMESSAGE #3:
  Children: ['UNIT']
  First child 'UNIT' has 11 sub-elements
    Sub-elements: ['NAME', 'GUID', 'ORIGINALNAME', 'ISUPDATINGTARGETID', 'ISDELETED']...

TALLYMESSAGE #4:
  Children: ['UNIT']
  First child 'UNIT' has 11 sub-elements
    Sub-elements: ['NAME', 'GUID', 'ORIGINALNAME', 'ISUPDATINGTARGETID', 'ISDELETED']...

TALLYMESSAGE #5:
  Children: ['UNIT']
  First child 'UNIT' has 12 sub-elements
    Sub-elements: ['NAME', 'GUID', 'ORIGINALNAME', 'ISUPDATINGTARGETID', 'ISDELETED']...

TALLYMESSAGE #6:
  Children: ['UNIT']
  First child 'UNIT' has 11 sub-elements
    Sub-elements: ['NAME', 'GUID', 'ORIGINALNAME', 'ISUPDATINGTARGETID', 'ISDELETED']...

TALLYMESSAGE #7:
  Children: ['UNIT']
  First child 'UNIT' has 11 sub-elements
    Sub-elements: ['NAME', 'GUID', 'ORIGINALNAME', 'ISUPDATINGTARGETID', 'ISDELETED']...

TALLYMESSAGE #8:
  Children: ['UNIT']
  First child 'UNIT' has 11 sub-elements
    Sub-elements: ['NAME', 'GUID', 'ORIGINALNAME', 'ISUPDATINGTARGETID', 'ISDELETED']...

TALLYMESSAGE #9:
  Children: ['UNIT']
  First child 'UNIT' has 12 sub-elements
    Sub-elements: ['NAME', 'GUID', 'ENTEREDBY', 'ORIGINALNAME', 'ISUPDATINGTARGETID']...

TALLYMESSAGE #10:
  Children: ['UNIT']
  First child 'UNIT' has 12 sub-elements
    Sub-elements: ['NAME', 'GUID', 'ORIGINALNAME', 'ISUPDATINGTARGETID', 'ISDELETED']...
Starting to parse InventoryMaster.xml...
Counting TALLYMESSAGE elements in file...
Error counting TALLYMESSAGE elements: 'utf-8' codec can't decode byte 0xff in position 0: invalid start byte
Total lines in file: 0
Expected TALLYMESSAGE elements: 0
Loading XML file...
Found 3345 TALLYMESSAGE elements to process
Processed 1000 messages...
Processed 2000 messages...
Processed 3000 messages...
Successfully parsed 3345 messages

==================================================
DEBUG STATISTICS
==================================================
Total lines in file: 0
TALLYMESSAGE elements found: 3345
Successfully parsed messages: 3345
Skipped messages (no main element): 0
Empty messages: 0
Parsing errors: 0
Saved 53 UNIT records to tally_output/tally_unit.csv
Saved 8 CURRENCY records to tally_output/tally_currency.csv
Saved 130 STOCKGROUP records to tally_output/tally_stockgroup.csv
Saved 2 GODOWN records to tally_output/tally_godown.csv
Saved 3127 STOCKITEM records to tally_output/tally_stockitem.csv
Saved 24 VOUCHERTYPE records to tally_output/tally_vouchertype.csv
Saved 1 COMPANY records to tally_output/tally_company.csv
Saved combined file with 3345 records to tally_output/tally_all_data.csv

Total records processed: 3345
Record types found: ['UNIT', 'CURRENCY', 'STOCKGROUP', 'GODOWN', 'STOCKITEM', 'VOUCHERTYPE', 'COMPANY']

==================================================
PARSING SUMMARY
==================================================

UNIT:
  Records: 53
  Fields: 16
  Sample fields: ALTERID, ASORIGINAL, DECIMALPLACES, ENTEREDBY, GUID, ISDELETED, ISGSTEXCLUDED, ISSECURITYONWHENENTERED, ISSIMPLEUNIT, ISUPDATINGTARGETID

CURRENCY:
  Records: 8
  Fields: 23
  Sample fields: ALTERID, ASORIGINAL, CURRENCY_NAME, CURRENCY_RESERVEDNAME, DAILYBUYINGRATES, DAILYSELLINGRATES, DAILYSTDRATES, DECIMALPLACES, DECIMALPLACESFORPRINTING, DECIMALSYMBOL

STOCKGROUP:
  Records: 130
  Fields: 40
  Sample fields: ADDITIONALUNITS, ALLOWUSEOFEXPIREDITEMS, ALTERID, ASORIGINAL, BASEUNITS, COSTINGMETHOD, ENTEREDBY, EXCISETARIFFDETAILS, EXTARIFFDUTYHEADDETAILS, GSTCLASSFNIGSTRATES

GODOWN:
  Records: 2
  Fields: 29
  Sample fields: ALLOWEXPORTREBATE, ALTERID, ASORIGINAL, ENABLEEXPORT, ENTEREDBY, EXCISEBONDDETAILS, EXCISECOMMISSIONERATEDETAILS, EXCISEDIVISIONDETAILS, EXCISELUTDETAILS, EXCISEMFGDETAILS

STOCKITEM:
  Records: 3127
  Fields: 97
  Sample fields: ACCOUNTAUDITENTRIES, ADDITIONALLEDGERS, ADDITIONALUNITS, ADJDIFFINFIRSTPURCLEDGER, ADJDIFFINFIRSTSALELEDGER, ALLOWUSEOFEXPIREDITEMS, ALTERID, ASORIGINAL, AUDITENTRIES, BASEUNITS

VOUCHERTYPE:
  Records: 24
  Fields: 66
  Sample fields: AFFECTSSTOCK, ALLOWCONSUMPTION, ALLOWMULTIPLETAXUNITSPERSERIES, ALTERID, ASMFGJRNL, ASORIGINAL, AUDITDETAILS, BEGINNINGNUMBER, COMMONNARRATION, DIFFACTQTY

COMPANY:
  Records: 1
  Fields: 2
  Sample fields: RECORD_TYPE, REMOTECMPINFO
