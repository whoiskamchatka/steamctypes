// Encodes the type of a function result or parameter as a number that tools/abi decodes:
// pointer * 10000000 + kind * 100000 + size in bytes. Pointers and references count alike,
// as the flat API passes references as pointers.
#pragma once

namespace abi {

template <class T, class = void> constexpr bool complete = false;
template <class T> constexpr bool complete<T, decltype(void(sizeof(T)))> = true;

constexpr unsigned long long POINTER = 10000000;
constexpr unsigned long long VOID = 100000, BOOL = 200000, CHAR = 300000, INT = 400000,
                             UINT = 500000, FLOAT = 600000, RECORD = 700000, OPAQUE = 800000,
                             ARRAY = 900000;

template <class T> constexpr unsigned long long value() {
    using U = __remove_cv(T);
    if constexpr (__is_same(U, bool)) return BOOL + sizeof(U);
    else if constexpr (__is_same(U, char)) return CHAR + sizeof(U);
    else if constexpr (__is_enum(U)) return INT + sizeof(U);  // the flat API passes enums as int
    else if constexpr (__is_integral(U)) return (__is_signed(U) ? INT : UINT) + sizeof(U);
    else if constexpr (__is_floating_point(U)) return FLOAT + sizeof(U);
    // Only reached as a pointer target: what it points to is not described further.
    else if constexpr (__is_void(U) || __is_pointer(U) || __is_function(U)) return OPAQUE;
    else if constexpr (!complete<U>) return OPAQUE;
    else if constexpr (__is_polymorphic(U)) return OPAQUE;  // an interface
    else if constexpr (__is_array(U)) return ARRAY + sizeof(U);
    else return RECORD + sizeof(U);
}

template <class T> constexpr unsigned long long code() {
    if constexpr (__is_void(T)) return VOID;
    else if constexpr (__is_pointer(T)) return POINTER + value<__remove_pointer(T)>();
    else if constexpr (__is_reference(T)) return POINTER + value<__remove_reference_t(T)>();
    else return value<T>();
}

template <class F> struct signature;
template <class R, class... A> struct signature<R(A...)> {
    static constexpr unsigned long long arity = sizeof...(A);
    using result = R;
    template <unsigned long long K> using param = __type_pack_element<K, A...>;
};

}  // namespace abi
