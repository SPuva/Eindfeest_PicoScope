import pypicosdk as psdk

scope = psdk.ps5000a()

scope.open_unit()
print(scope.get_unit_serial())
scope.close_unit()