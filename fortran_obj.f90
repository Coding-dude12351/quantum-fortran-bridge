subroutine eval_obj(x, n, val) bind(C)
    use iso_c_binding
    implicit none

    integer(c_int), value :: n
    real(c_float), intent(in) :: x(n)
    real(c_float), intent(out) :: val

    val = x(1)*x(2) + x(2)*x(3) + x(1)*x(3)
end subroutine eval_obj
