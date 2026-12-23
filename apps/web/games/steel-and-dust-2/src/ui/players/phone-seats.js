export function installPhoneSeats({ phones, seats, menus }) {
  phones.onJoin = seats.phoneJoined;
  phones.onSeat = seats.phoneAsks;
  phones.seatOf = seats.seatOfPhone;

  seats.onChange = () => {
    phones.tellSeats();
    if (menus.top() === 'players') {
      menus.refresh();
      menus.select(menus.panels.players.nextStep());
    }
  };
}
