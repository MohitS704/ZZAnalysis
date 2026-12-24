from ZZAnalysis.NanoAnalysis.tools import setConf
__probs = [   {   'Name': 'Native',
        'context': 'LHE',
        'Process': 'HSMHiggs',
        'Production': 'ZZGG',
        'MatrixElement': 'MCFM',
        'Couplings': {'ghz1': [1, 0], 'kappa_top': [1, 0], 'kappa_bot': [1, 0]},
        'Prod': False,
        'Dec': True,
        'H_MassWidth': [124.5, -1],
        'computeprop': False,
        'addPmavjj': False}]
    
for __prob in __probs:
    setConf("probabilities", __prob, append=True)
    
del __probs, __prob
