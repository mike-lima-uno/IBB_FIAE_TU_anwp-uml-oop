from c3_remote_control import RemoteControl


def main() -> None:
    remote = RemoteControl()
    print("Start:", remote.get_status())

    remote.turn_on()
    remote.set_volume(25)
    remote.add_program("News")
    remote.add_program("Dokumentation")
    print("Eingeschaltet und eingerichtet:", remote.get_status())

    remote.next_channel()
    remote.volume_up()
    print("Naechster Sender, Lautstaerke erhoeht:", remote.get_status())

    remote.set_channel(5)
    remote.previous_channel()
    remote.volume_down()
    print("Sender 4, Lautstaerke verringert:", remote.get_status())

    remote.turn_off()
    print("Ausgeschaltet:", remote.get_status())


if __name__ == "__main__":
    main()
