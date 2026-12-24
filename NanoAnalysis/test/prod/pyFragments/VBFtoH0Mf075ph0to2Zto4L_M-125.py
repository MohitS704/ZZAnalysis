from ZZAnalysis.NanoAnalysis.tools import setConf
__probs = [   {   'Name': 'Native',
        'context': 'LHE',
        'Process': 'HSMHiggs',
        'Production': 'JJEW',
        'MatrixElement': 'MCFM',
        'Couplings': {'ghz1': [1, 0], 'ghw1': [1, 0], 'ghz4': [0.284929, 0], 'ghw4': [0.284929, 0]},
        'Dec': True,
        'Prod': True,
        'computeprop': False,
        'separatewwzz': False,
        'addPmavjj': False,
        'H_MassWidth': [125, 0.00407]}]
    
for __prob in __probs:
    setConf("probabilities", __prob, append=True)
    
del __probs, __prob
