sig Room {}
sig Guest { stays: set Room }

fact OneRoomPerGuest {
  all g: Guest | lone g.stays
}

fact UsedHotel {
  no Guest
}

fact NoStrandedGuests {
  all g: Guest | some g.stays
}
