import React from 'react';
import styles from '../styles/blog.module.css';
import Link from 'next/link';

function Blog() {
  return (
    <div className={styles.blog}>
      <div className={styles.popular_topics}>
        <h4>Popular topics are....</h4>
        <Link href="/components/blog_data/servicenow.json">
          <div className={styles.para}>
            <h5>How to learn Service Now</h5>
            <p>Servicenow is the best platform and on-demand course</p>
          </div>
        </Link>
        <Link href="/components/blog_data/nextjs.json">
          <div className={styles.para}>
            <h5>How to learn Next Js</h5>
            <p>Next Js is the best platform and on-demand course</p>
          </div>
        </Link>
        <Link href="/components/blog_data/reactjs.json">
          <div className={styles.para}>
            <h5>How to learn React Js</h5>
            <p>React JS is the best platform and on-demand course</p>
          </div>
        </Link>
        <Link href="../components/blog_data/nodejs.json">
          <div className={styles.para}>
            <h5>How to learn Node Js</h5>
            <p>Node Js is the best platform and on-demand course</p>
          </div>
        </Link>
      </div>
    </div>
  );
}

export default Blog;
