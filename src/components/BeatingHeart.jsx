import { useEffect, useState } from 'react'

function BeatingHeart() {
  const [isBeating, setIsBeating] = useState(false)

  useEffect(() => {
    // 每 0.5 秒触发一次心跳
    const interval = setInterval(() => {
      setIsBeating(true)
      setTimeout(() => setIsBeating(false), 250) // 跳动持续 0.25 秒
    }, 500)

    return () => clearInterval(interval)
  }, [])

  // 使用参数方程生成爱心路径（标准可爱版本）
  const generateHeartPath = () => {
    const points = []
    const scale = 16

    for (let t = 0; t <= 2 * Math.PI; t += 0.01) {
      // 使用经典的爱心参数方程，调整系数让形状更可爱
      const x = 16 * Math.pow(Math.sin(t), 3)
      const y = -(13 * Math.cos(t) - 5 * Math.cos(2 * t) - 2 * Math.cos(3 * t) - Math.cos(4 * t))
      points.push(`${x * scale},${y * scale}`)
    }

    return `M ${points.join(' L ')} Z`
  }

  // 生成随机星星
  const generateStars = (count) => {
    return Array.from({ length: count }, (_, i) => ({
      id: i,
      x: Math.random() * 100,
      y: Math.random() * 100,
      size: Math.random() * 2 + 1,
      opacity: Math.random() * 0.5 + 0.3,
      animationDelay: Math.random() * 3
    }))
  }

  const stars = generateStars(100)

  return (
    <div className="relative flex flex-col items-center justify-center gap-12 min-h-screen overflow-hidden">
      {/* 星星背景 */}
      <div className="absolute inset-0 overflow-hidden">
        {stars.map((star) => (
          <div
            key={star.id}
            className="absolute rounded-full bg-white animate-twinkle"
            style={{
              left: `${star.x}%`,
              top: `${star.y}%`,
              width: `${star.size}px`,
              height: `${star.size}px`,
              opacity: star.opacity,
              animationDelay: `${star.animationDelay}s`,
              boxShadow: `0 0 ${star.size * 2}px rgba(255, 255, 255, 0.8)`
            }}
          />
        ))}
      </div>

      {/* 内容层 */}
      <div className="relative z-10 flex flex-col items-center justify-center gap-12">
      {/* 静态文字 */}
      <h1
        className="text-4xl md:text-5xl font-bold text-center text-red-500"
        style={{
          textShadow: '0 0 20px rgba(239, 68, 68, 0.5)',
          letterSpacing: '0.05em'
        }}
      >
        爱心照耀祖国，祝愿我的祖国青春永驻！
      </h1>

      {/* 爱心动画 */}
      <div className="relative">
        <svg
          width="600"
          height="600"
          viewBox="-400 -400 800 800"
          className={`transition-transform duration-200 ${
            isBeating ? 'scale-110' : 'scale-100'
          }`}
        >
          <defs>
            {/* 由内向外的红色渐变 */}
            <radialGradient id="heartGradient" cx="50%" cy="50%" r="50%">
              <stop offset="0%" stopColor="#ff0000" stopOpacity="1" />
              <stop offset="30%" stopColor="#ff1a1a" stopOpacity="0.95" />
              <stop offset="60%" stopColor="#ff3333" stopOpacity="0.85" />
              <stop offset="80%" stopColor="#ff4d4d" stopOpacity="0.7" />
              <stop offset="100%" stopColor="#ff6666" stopOpacity="0.5" />
            </radialGradient>

            {/* 发光效果 */}
            <filter id="glow">
              <feGaussianBlur stdDeviation="4" result="coloredBlur"/>
              <feMerge>
                <feMergeNode in="coloredBlur"/>
                <feMergeNode in="SourceGraphic"/>
              </feMerge>
            </filter>
          </defs>

          {/* 爱心主体 */}
          <path
            d={generateHeartPath()}
            fill="url(#heartGradient)"
            filter="url(#glow)"
            stroke="#ff0000"
            strokeWidth="2"
          />
        </svg>

        {/* 额外的光晕效果 */}
        <div
          className={`absolute inset-0 rounded-full transition-opacity duration-200 ${
            isBeating ? 'opacity-60' : 'opacity-30'
          }`}
          style={{
            background: 'radial-gradient(circle, rgba(255,0,0,0.3) 0%, transparent 70%)',
            filter: 'blur(40px)',
            transform: 'scale(1.2)'
          }}
        />
      </div>
      </div>
    </div>
  )
}

export default BeatingHeart
