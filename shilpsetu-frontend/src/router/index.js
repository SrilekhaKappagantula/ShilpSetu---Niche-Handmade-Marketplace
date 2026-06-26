import { createRouter, createWebHistory } from 'vue-router'

// Lazy-load pages for performance
const Home        = () => import('@/pages/HomePage.vue')
const Products    = () => import('@/pages/ProductsPage.vue')
const ProductDetail = () => import('@/pages/ProductDetailPage.vue')
const BuyerProfile = () =>
  import('@/pages/BuyerProfilePage.vue')

const EditBuyerProfile = () =>
  import('@/pages/EditBuyerProfilePage.vue')

const ArtisanProfile = () =>
  import('@/pages/artisan/ArtisanProfilePage.vue')

const EditArtisanProfile = () =>
  import('@/pages/artisan/EditProfilePage.vue')
const MeetTheMaker = () => import('@/pages/MeetTheMakerPage.vue')
const Cart        = () => import('@/pages/CartPage.vue')
const Checkout    = () => import('@/pages/CheckoutPage.vue')
const Orders      = () => import('@/pages/OrdersPage.vue')
const Login       = () => import('@/pages/auth/LoginPage.vue')
const Register    = () => import('@/pages/auth/RegisterPage.vue')
const ArtisanDashboard = () => import('@/pages/artisan/DashboardPage.vue')
const AdminDashboard   = () => import('@/pages/admin/DashboardPage.vue')
const NotFound    = () => import('@/pages/NotFoundPage.vue')
const ArtisanProducts = () =>
  import('@/pages/artisan/ProductsPage.vue')

const AddProduct = () =>
  import('@/pages/artisan/AddProductPage.vue')

const EditProduct = () =>
  import('@/pages/artisan/EditProductPage.vue')
const ArtisanProductDetail = () =>
  import('@/pages/artisan/ProductDetailPage.vue')
const StoriesPage =
() => import(
'@/pages/artisan/StoriesPage.vue'
)

const AddStoryPage =
() => import(
'@/pages/artisan/AddStoryPage.vue'
)

const EditStoryPage =
() => import(
'@/pages/artisan/EditStoryPage.vue'
)

const StoryDetailPage =
() => import(
'@/pages/artisan/StoryDetailPage.vue'
)

const ManageAddresses = () =>
  import('@/pages/ManageAddressesPage.vue')

const ArtisanOrders = () =>
  import('@/pages/artisan/Orders.vue')

const ArtisanOrderDetails = () =>
  import('@/pages/artisan/OrderDetails.vue')

const AdminUsersPage = () =>
   import('@/pages/admin/AdminUsersPage.vue')

const AdminProductsPage = () =>
  import('@/pages/admin/AdminProductsPage.vue')

const AdminCategoriesPage = () =>
  import('@/pages/admin/AdminCategoriesPage.vue')

const AdminOrdersPage = () =>
  import('@/pages/admin/AdminOrdersPage.vue')

const AddCategory =
() => import(
'@/pages/admin/AddCategoryPage.vue'
)

const InvoicePage = () =>
  import('@/pages/InvoicePage.vue')

const ArtisansView = () =>
  import('@/pages/artisan/ArtisansView.vue')

const ArtisanStoreView = () =>
  import('@/pages/artisan/ArtisanStoreView.vue')

const WishlistPage = () =>
  import('@/pages/Wishlist.vue')



const routes = [
  { path: '/',                    name: 'Home',           component: Home },
  { path: '/products',            name: 'Products',       component: Products },
  { path: '/products/:id',        name: 'ProductDetail',  component: ProductDetail },
  { path: '/addresses',    name: 'ManageAddresses', component: ManageAddresses },
  { path: '/meet-the-maker',      name: 'MeetTheMaker',   component: MeetTheMaker },
  { path: '/cart',                name: 'Cart',           component: Cart },
  { path: '/checkout',            name: 'Checkout',       component: Checkout, meta: { requiresAuth: true } },
  { path: '/orders',              name: 'Orders',         component: Orders,   meta: { requiresAuth: true } },
  { path: '/login',               name: 'Login',          component: Login },
  { path: '/register',            name: 'Register',       component: Register },
  { path: '/artisan/dashboard',   name: 'ArtisanDash',    component: ArtisanDashboard, meta: { requiresAuth: true, role: 'artisan' } },
  { path: '/admin/dashboard',     name: 'AdminDash',      component: AdminDashboard,   meta: { requiresAuth: true, role: 'admin' } },
  { path: '/:pathMatch(.*)*',     name: 'NotFound',       component: NotFound },
  { path : '/artisan/orders', name: 'ArtisanOrders', component: ArtisanOrders, meta: { requiresAuth: true, role: 'artisan' } },
  {
  path: '/buyer/profile',
  name: 'BuyerProfile',
  component: BuyerProfile,
  meta: {
    requiresAuth: true,
    role: 'buyer'
  }
},
{
  path: '/artisan/orders/:id',
  name: 'ArtisanOrderDetails',
  component: ArtisanOrderDetails,
  meta: {
    requiresAuth: true,
    role: 'artisan'
  }
},

{
  path: '/profile/edit',
  name: 'EditBuyerProfile',
  component: EditBuyerProfile,
  meta: {
    requiresAuth: true,
    role: 'buyer'
  }
},

{
  path: '/artisan/profile',
  name: 'ArtisanProfile',
  component: ArtisanProfile,
  meta: {
    requiresAuth: true,
    role: 'artisan'
  }
},

{
  path: '/artisan/profile/edit',
  name: 'EditArtisanProfile',
  component: EditArtisanProfile,
  meta: {
    requiresAuth: true,
    role: 'artisan'
  }
},
{
  path: '/artisan/products',
  name: 'ArtisanProducts',
  component: ArtisanProducts,
  meta: {
    requiresAuth: true,
    role: 'artisan'
  }
},

{
  path: '/artisan/products/add',
  name: 'AddProduct',
  component: AddProduct,
  meta: {
    requiresAuth: true,
    role: 'artisan'
  }
},

{
  path: '/artisan/products/edit/:id',
  name: 'EditProduct',
  component: EditProduct,
  meta: {
    requiresAuth: true,
    role: 'artisan'
  }
},
{
  path: '/artisan/products/:id',
  name: 'ArtisanProductDetail',
  component: ArtisanProductDetail,
  meta: {
    requiresAuth: true,
    role: 'artisan'
  }
},
{
 path:'/artisan/stories',
 component:StoriesPage,
 meta:{
   requiresAuth:true,
   role:'artisan'
 }
},

{
 path:'/artisan/stories/add',
 component:AddStoryPage,
 meta:{
   requiresAuth:true,
   role:'artisan'
 }
},

{
 path:'/artisan/stories/:id',
 component:StoryDetailPage,
 meta:{
   requiresAuth:true,
   role:'artisan'
 }
},

{
 path:'/artisan/stories/edit/:id',
 component:EditStoryPage,
 meta:{
   requiresAuth:true,
   role:'artisan'
 }
},

{
 path:'/admin/users',
 component:AdminUsersPage,
 meta:{
   requiresAuth:true,
   role:'admin'
 }
},

{
 path:'/admin/products',
 component:AdminProductsPage,
 meta:{
   requiresAuth:true,
   role:'admin'
 }
},

{
 path:'/admin/categories',
 component:AdminCategoriesPage,
 meta:{
   requiresAuth:true,
   role:'admin'
 }
},

{
  path:'/admin/categories/add',
  component:AddCategory,
  meta:{
    requiresAuth:true,
    role:'admin'
  }
},

{
 path:'/admin/orders',
 component:AdminOrdersPage,
 meta:{
   requiresAuth:true,
   role:'admin'
 }
},
{
  path: "/invoice/:id",
  component: InvoicePage
},
{
  path: "/artisans",
  component: ArtisansView
},

{
  path: "/artisan/:id",
  component: ArtisanStoreView
},
{
  path: "/wishlist",
  component: WishlistPage
}
]

const router = createRouter({
  history: createWebHistory(),
  routes,
  scrollBehavior(to, from, savedPosition) {
    if (savedPosition) return savedPosition
    return { top: 0 }
  }
})

// Route guard for protected pages
router.beforeEach((to, from, next) => {
  const token = localStorage.getItem('shilpsetu_token')
  if (to.meta.requiresAuth && !token) {
    next({ name: 'Login', query: { redirect: to.fullPath } })
  } else {
    next()
  }
})

export default router
