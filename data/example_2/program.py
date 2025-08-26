def logs():
    import re
    with open('assets/logdata.txt', 'r') as file:
        logdata = file.read()
    ### FIX CODE BELOW 
    pattern = """
    (\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})        # host %h
    ( - ([\S]*))                                                   # user_name %u
    \[(.+)\]                                                        # time %t
    \s\"(\w\.+)\"                                             # request "%r"
    """
    result = [item.groupdict() for item in 
        re.findall(pattern, logdata, re.VERBOSE)]
    ### FIX CODE ABOVE
    #raise NotImplementedError()
    return result
