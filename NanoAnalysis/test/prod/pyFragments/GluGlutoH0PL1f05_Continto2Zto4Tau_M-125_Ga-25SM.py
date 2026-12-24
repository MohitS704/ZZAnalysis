from ZZAnalysis.NanoAnalysis.tools import setConf
__probs = [   {   'Name': 'Native',
        'context': 'LHE',
        'Process': 'bkgZZ_SMHiggs',
        'Production': 'ZZGG',
        'MatrixElement': 'MCFM',
        'Couplings': {'kappa_top': [1, 0], 'kappa_bot': [1, 0], 'ghz1': [3.1260052406, 0], 'ghz1_prime2': [-18511.9216941165, 0]},
        'Prod': False,
        'Dec': True,
        'computeprop': False,
        'addPmavjj': False,
        'H_MassWidth': [125, 0.10175]}]
    
for __prob in __probs:
    setConf("probabilities", __prob, append=True)
    
del __probs, __prob
