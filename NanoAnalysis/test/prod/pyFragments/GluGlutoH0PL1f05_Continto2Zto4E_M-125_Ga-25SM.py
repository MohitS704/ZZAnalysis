from ZZAnalysis.NanoAnalysis.tools import setConf
__probs = [   {   'Name': 'Native',
        'context': 'LHE',
        'Process': 'bkgZZ_SMHiggs',
        'Production': 'ZZGG',
        'MatrixElement': 'MCFM',
        'Couplings': {'kappa_top': [1, 0], 'kappa_bot': [1, 0], 'ghz1': [0.9885296538, 0], 'ghz1_prime2': [-5853.9836420091, 0]},
        'Prod': False,
        'Dec': True,
        'computeprop': False,
        'addPmavjj': False,
        'H_MassWidth': [125, 0.10175]}]
    
for __prob in __probs:
    setConf("probabilities", __prob, append=True)
    
del __probs, __prob
