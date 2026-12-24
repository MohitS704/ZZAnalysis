from ZZAnalysis.NanoAnalysis.tools import setConf
__probs = [   {   'Name': 'Native',
        'context': 'LHE',
        'Process': 'bkgZZ_SMHiggs',
        'Production': 'JJEW',
        'MatrixElement': 'MCFM',
        'Couplings': {   'ghz1': [1, 0],
                         'ghw1': [1, 0],
                         'ghz1_prime2': [-1549.165, 0],
                         'ghw1_prime2': [-1549.165, 0]},
        'Dec': True,
        'Prod': True,
        'computeprop': False,
        'separatewwzz': False,
        'addPmavjj': False,
        'H_MassWidth': [125, 0.00407]}]
    
for __prob in __probs:
    setConf("probabilities", __prob, append=True)
    
del __probs, __prob
