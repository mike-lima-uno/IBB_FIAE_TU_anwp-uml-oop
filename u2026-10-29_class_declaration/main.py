from u9_remote_control import RemoteControl

if __name__ == "__main__":
    remote = RemoteControl()
    print(f"{remote.get_status()}\n")
    
    remote.turn_on()
    remote.set_volume(25)
    remote.add_program("News")
    print(f"{remote.get_status()}\n")
    
    remote.next_channel()
    print(f"{remote.get_status()}\n")

    print(f"{remote.get_status()}\n")

# OUTPUT
# - - - -

##    \anwp-oop-uml_wilfried_teichert\u2026-10-29_class_declaration\main.py
##    should be off
##    {'is_on': False, 'volume': 10, 'current_channel': 1, 'programmed_list': []}
##
##    should be on, vol 25, ch 1, prog News
##    {'is_on': True, 'volume': 25, 'current_channel': 1, 'programmed_list': ['News']}
##
##    shoud be ch 2
##    {'is_on': True, 'volume': 25, 'current_channel': 2, 'programmed_list': ['News']}
##
