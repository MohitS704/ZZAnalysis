from ZZAnalysis.NanoAnalysis.tools import setConf
__probs = [   {   'Name': 'Native',
        'context': 'LHE',
        'Process': 'bkgZZ',
        'Production': 'ZZGG',
        'MatrixElement': 'MCFM',
        'Couplings': {},
        'Prod': False,
        'Dec': True,
        'computeprop': False,
        'addPmavjj': False,
        'H_MassWidth': [125, 0.00407]}]
    
for __prob in __probs:
    setConf("probabilities", __prob, append=True)
    
del __probs, __prob
