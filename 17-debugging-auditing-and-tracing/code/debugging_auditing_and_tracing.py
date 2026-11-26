import logging
logging.basicConfig(level=logging.INFO, format='%(message)s')
logger = logging.getLogger('training')
def audit(request_id, action, status):
    logger.info('request=%s action=%s status=%s', request_id, action, status)
if __name__ == '__main__':
    audit('demo-1','stock_lookup','ok')
