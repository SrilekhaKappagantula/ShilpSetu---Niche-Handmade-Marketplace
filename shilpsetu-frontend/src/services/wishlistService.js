import axios from 'axios'

const API =
'http://localhost:5000/api'

function getToken() {

  return localStorage.getItem(
    'shilpsetu_token'
  )
}

export async function addToWishlist(
  productId
) {

  return axios.post(

    `${API}/wishlist/${productId}`,

    {},

    {
      headers: {
        Authorization:
        `Bearer ${getToken()}`
      }
    }

  )
}

export async function removeFromWishlist(
  productId
) {

  return axios.delete(

    `${API}/wishlist/${productId}`,

    {
      headers: {
        Authorization:
        `Bearer ${getToken()}`
      }
    }

  )
}

export async function getWishlist() {

  return axios.get(

    `${API}/wishlist`,

    {
      headers: {
        Authorization:
        `Bearer ${getToken()}`
      }
    }

  )
}