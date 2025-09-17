import React from 'react'
import styles from '../styles/Home.module.css'
import Link from 'next/link'
function Navbar() {
  return (
    <div>
      <nav className={styles.nav}>
        <ul>
          <li><Link href="/">Home</Link></li>
          <li><Link href="/About">About</Link></li>
          <li><Link href="/blog">Blogs</Link></li>
          <li><Link href = "/ContactUs">Contact Us</Link></li>
        </ul>
    </nav>
    </div>
  )
}

export default Navbar
