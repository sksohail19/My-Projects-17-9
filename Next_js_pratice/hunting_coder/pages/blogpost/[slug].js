import { useRouter } from 'next/router'
import React, { Component } from 'react'

const slug = () => {
    const router = useRouter();
    const { slug } = router.query;
    return (
        <div>
            <h1>This is page is about {slug}</h1>
        </div>
    )
}

export default slug;
