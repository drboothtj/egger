'''
errors for egger
'''

class EggerError(Exception):
    '''
    base error class for egger
    '''

class BadArgumentsError(EggerError):
    '''
    error raised when arguments provided are bad
    '''

class BadHeaderError(EggerError):
    '''
    error raised when files are missing expected headers
    '''

class MissingAnnotationsError(EggerError):
    '''
    error raised when files are missing expected headers
    '''
